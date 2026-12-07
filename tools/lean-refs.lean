/-
Print, for every declaration of the given modules that is under one of the given roots, the declarations its type
and its value refer to, one JSON object a line. Run by tools/lean-refs.py inside a build of the folder:

    lake env lean --run <this file> <roots, comma-separated> <names, comma-separated> <module> ... -- <module> ...

It imports the compiled modules and reads the environment; nothing is elaborated. The modules come in two groups,
because the folder declares each compared theorem twice under one name, in `Challenge/` with `sorry` and in
`proof/` with its proof, and one environment cannot hold both. The first group is read first.

A line for a declaration of the first group is

    {"n": name, "k": kind, "m": module, "t": [names its type refers to], "v": [names its value refers to],
     "lib": how many declarations outside the roots the two refer to, "is": name or null}

where `t` and `v` hold only declarations under the roots, sorted, and `v` leaves out what `t` has, and `is` is
the declaration the type is when the type is one name and nothing else (`theorem t : P`, with `P` a proposition
defined elsewhere), and null otherwise. A name is
printed as Lean prints it, so a private name keeps its `_private.<module>.0.` prefix. The kind is the constructor
of Lean's ConstantInfo: axiom, def, theorem, opaque, quot, inductive, ctor, recursor.

After those lines comes one line for each of the given names, in the order given:

    {"of": name, "axioms": [every axiom its type and value reach]}

and one line `{"all": how many declarations the given names reach together, "axioms": [the axioms they reach]}`.
Reaching follows the references of types and values through every declaration, the library's included, and from
an inductive type to its constructors, from a constructor or a recursor to its type. It is this file's own walk,
not Lean's `#print axioms`: one walk from all the names together, and then, for each axiom met, a walk back from
it over the references the first walk followed.

Then the second group is imported alone, and for every declaration of its modules that is under one of the roots
comes a line

    {"c": name, "k": kind, "m": module, "sorry": whether its value refers to `sorryAx`,
     "there": the kind of the first group's declaration of that name, or null,
     "type": whether the two have the same universe parameters and the same type}

where two types are the same when Lean's `==` on expressions says so: the same term up to the names of bound
variables. The constants a type names are compared by name only. Nothing here checks that a name means the same
in both groups; the two groups import the modules outside the second group from the same compiled files.
-/
import Lean
open Lean

def kindOf : ConstantInfo → String
  | .axiomInfo _ => "axiom"
  | .defnInfo _ => "def"
  | .thmInfo _ => "theorem"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quot"
  | .inductInfo _ => "inductive"
  | .ctorInfo _ => "ctor"
  | .recInfo _ => "recursor"

def valueConsts (ci : ConstantInfo) : Array Name :=
  match ci.value? (allowOpaque := true) with
  | some v => v.getUsedConstants
  | none => #[]

/-- The declarations a declaration refers to: those of its type and value, and the others of its inductive block. -/
def refsOf (ci : ConstantInfo) : Array Name :=
  let base := ci.type.getUsedConstants ++ valueConsts ci
  match ci with
  | .inductInfo v => base ++ v.ctors.toArray ++ v.all.toArray
  | .ctorInfo v => base.push v.induct
  | .recInfo v => base ++ v.all.toArray
  | _ => base

def sortedNames (xs : Array Name) : Array String :=
  (xs.map (·.toString)).qsort (· < ·)

def splitAt (sep : String) : List String → List String × List String
  | [] => ([], [])
  | x :: xs => if x == sep then ([], xs) else let (a, b) := splitAt sep xs; (x :: a, b)

unsafe def main (args : List String) : IO Unit := do
  match args with
  | [] | [_] => throw <| IO.userError "usage: lean-refs.lean <roots> <names> <module> ... -- <module> ..."
  | rootsArg :: namesArg :: modArgs =>
    let roots := (rootsArg.splitOn ",").map String.toName
    let inRoots (m : Name) : Bool := roots.any (fun r => r.isPrefixOf m)
    let (firstMods, secondMods) := splitAt "--" modArgs
    initSearchPath (← findSysroot)
    let out ← IO.getStdout

    -- the first group
    let imports := firstMods.toArray.map (fun s => ({ module := s.toName } : Import))
    let env ← importModules imports {} (trustLevel := 1024) (loadExts := false)
    let modNames := env.header.moduleNames
    let moduleOf (n : Name) : Option Name := (env.getModuleIdxFor? n).map (fun i => modNames[i.toNat]!)
    let ours (x : Name) : Bool := match moduleOf x with
      | some mx => inRoots mx
      | none => false
    let mut count := 0
    for (n, ci) in env.constants.map₁.toList do
      match moduleOf n with
      | none => pure ()
      | some m =>
        if inRoots m then
          let tSet : NameSet := ci.type.getUsedConstants.foldl (fun s x => s.insert x) {}
          let vSet : NameSet := (valueConsts ci).foldl (fun s x => if tSet.contains x then s else s.insert x) {}
          let tOurs := tSet.toArray.filter ours
          let vOurs := vSet.toArray.filter ours
          let lib := (tSet.toArray.filter (fun x => !ours x)).size + (vSet.toArray.filter (fun x => !ours x)).size
          let isName : Json := match ci.type with
            | .const c _ => toJson c.toString
            | _ => Json.null
          out.putStrLn (Json.mkObj [
            ("n", toJson n.toString), ("k", toJson (kindOf ci)), ("m", toJson m.toString),
            ("t", toJson (sortedNames tOurs)), ("v", toJson (sortedNames vOurs)), ("lib", toJson lib),
            ("is", isName)]).compress
          count := count + 1

    -- one walk from all the names, keeping who referred to whom
    let names := (namesArg.splitOn ",").map String.toName
    let mut seen : NameSet := {}
    let mut todo : Array Name := #[]
    let mut back : Std.HashMap Name (Array Name) := {}
    let mut axioms : Array Name := #[]
    for nm in names do
      if (env.find? nm).isNone then throw <| IO.userError s!"lean-refs: no declaration {nm}"
      if !seen.contains nm then
        seen := seen.insert nm
        todo := todo.push nm
    while !todo.isEmpty do
      let x := todo.back!
      todo := todo.pop
      match env.find? x with
      | none => throw <| IO.userError s!"lean-refs: the names reach {x}, which is no declaration"
      | some ci =>
        if let .axiomInfo _ := ci then axioms := axioms.push x
        let rs : NameSet := (refsOf ci).foldl (fun s y => s.insert y) {}
        for y in rs.toArray do
          back := back.alter y (fun o => some ((o.getD #[]).push x))
          if !seen.contains y then
            seen := seen.insert y
            todo := todo.push y
    -- for each axiom, what reaches it
    let mut reach : Array (Name × NameSet) := #[]
    for a in axioms do
      let mut got : NameSet := ({} : NameSet).insert a
      let mut work : Array Name := #[a]
      while !work.isEmpty do
        let x := work.back!
        work := work.pop
        for y in back.getD x #[] do
          if !got.contains y then
            got := got.insert y
            work := work.push y
      reach := reach.push (a, got)
    for nm in names do
      let mine := (reach.filter (fun (_, got) => got.contains nm)).map (·.1)
      out.putStrLn (Json.mkObj [("of", toJson nm.toString), ("axioms", toJson (sortedNames mine))]).compress
    out.putStrLn (Json.mkObj [("all", toJson seen.size), ("axioms", toJson (sortedNames axioms))]).compress

    -- the second group, alone
    let imports2 := secondMods.toArray.map (fun s => ({ module := s.toName } : Import))
    let env2 ← importModules imports2 {} (trustLevel := 1024) (loadExts := false)
    let modNames2 := env2.header.moduleNames
    let mut count2 := 0
    for (n, ci) in env2.constants.map₁.toList do
      match (env2.getModuleIdxFor? n).map (fun i => modNames2[i.toNat]!) with
      | none => pure ()
      | some m =>
        if inRoots m && secondMods.contains m.toString then
          let other := env.find? n
          let same := match other with
            | some ci' => ci'.levelParams == ci.levelParams && ci'.type == ci.type
            | none => false
          out.putStrLn (Json.mkObj [
            ("c", toJson n.toString), ("k", toJson (kindOf ci)), ("m", toJson m.toString),
            ("sorry", toJson ((valueConsts ci).contains ``sorryAx)),
            ("there", match other with | some ci' => toJson (kindOf ci') | none => Json.null),
            ("type", toJson same)]).compress
          count2 := count2 + 1
    IO.eprintln s!"lean-refs: {count} declarations under {rootsArg} in {firstMods.length} modules, {count2} in {secondMods.length} more"
