use "selection_solution.sml";

fun names (l : student list) =
  String.concatWith " " (map (fn (s : student) => #id s ^ "/" ^ Real.toString (#score s)) l);

fun showClass (chosen, dropped) =
  print ("  chosen (" ^ Int.toString (length chosen) ^ "): " ^ names chosen ^ "\n"
         ^ "  dropped (" ^ Int.toString (length dropped) ^ "): " ^ names dropped ^ "\n");

fun mk c (id, name, sc) : student = {class = c, id = id, name = name, score = sc};

(* ---- basic tests, ratio 0.3 ---- *)
val _ = print "===== basic tests, ratio = 0.3 =====\n";

val a = [mk "A" ("01", "a1", 91.0), mk "A" ("02", "a2", 85.0), mk "A" ("03", "a3", 78.0),
         mk "A" ("04", "a4", 95.0), mk "A" ("05", "a5", 62.0), mk "A" ("06", "a6", 88.0),
         mk "A" ("07", "a7", 73.0), mk "A" ("08", "a8", 59.0), mk "A" ("09", "a9", 81.0),
         mk "A" ("10", "a10", 66.0)];
val _ = print "class A: 10 students -> ceil(0.3*10) = 3\n";
val _ = app showClass (selection 0.3 a);

val b = [mk "B" ("11", "b1", 70.0), mk "B" ("12", "b2", 90.0), mk "B" ("13", "b3", 40.0),
         mk "B" ("14", "b4", 55.0), mk "B" ("15", "b5", 99.0)];
val _ = print "class B: 5 students -> ceil(0.3*5 = 1.5) = 2   (round UP)\n";
val _ = app showClass (selection 0.3 b);

(* class C: ranks 2, 3, 4 all have 85 -> quota 2, but the cut-off score is tied, so all 3 go in *)
val c = [mk "C" ("21", "c1", 92.0), mk "C" ("22", "c2", 85.0), mk "C" ("23", "c3", 85.0),
         mk "C" ("24", "c4", 85.0), mk "C" ("25", "c5", 70.0), mk "C" ("26", "c6", 60.0)];
val _ = print "class C: 6 students -> ceil(0.3*6) = 2, but 3 students share the cut-off 85 -> 4 chosen\n";
val _ = app showClass (selection 0.3 c);

val d = [mk "D" ("31", "d1", 10.0), mk "D" ("32", "d2", 20.0), mk "D" ("33", "d3", 30.0)];
val _ = print "class D: 3 students, ratio = 1.0 -> everybody\n";
val _ = app showClass (selection 1.0 d);

val e = [mk "E" ("41", "e1", 50.0)];
val _ = print "class E: 1 student, ratio = 0.3 -> ceil(0.3) = 1\n";
val _ = app showClass (selection 0.3 e);

(* several classes, input order shuffled *)
val _ = print "===== several classes mixed together, ratio = 0.5 =====\n";
val mixed = [mk "B" ("12", "b2", 90.0), mk "A" ("01", "a1", 91.0), mk "C" ("21", "c1", 92.0),
             mk "A" ("02", "a2", 85.0), mk "B" ("11", "b1", 70.0), mk "C" ("25", "c5", 70.0)];
val _ = app (fn (ch, dr) => (print ("  class " ^ #class (hd ch) ^ "\n"); showClass (ch, dr)))
            (selection 0.5 mixed);

(* corner cases: empty input, ratio 0 *)
val _ = print "===== corner cases =====\n";
val _ = print ("  empty input -> " ^ Int.toString (length (selection 0.3 [])) ^ " classes\n");
val (ch0, dr0) = hd (selection 0.0 a);
val _ = print ("  ratio = 0.0, class A: chosen " ^ Int.toString (length ch0)
               ^ ", dropped " ^ Int.toString (length dr0) ^ "\n");

(* ---- the file based part ---- *)
val _ = print "===== CSV files (ratio = 0.3) =====\n";
val _ = runSelection (0.3, "students.csv", "total.csv", "stulist.csv");

fun cat file =
  let val ins = TextIO.openIn file
      val s = TextIO.inputAll ins
      val _ = TextIO.closeIn ins
  in s end;
val _ = print ("--- students.csv ---\n" ^ cat "students.csv");
val _ = print ("--- total.csv ---\n" ^ cat "total.csv");
val _ = print ("--- stulist.csv ---\n" ^ cat "stulist.csv");
