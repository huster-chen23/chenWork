use "selection_solution.sml";

fun names (l : student list) =
  String.concatWith " " (map (fn (s : student) => #id s ^ "/" ^ Real.toString (#score s)) l);
fun showClass (chosen, dropped) =
  print ("    chosen (" ^ Int.toString (length chosen) ^ "): " ^ names chosen ^ "\n"
         ^ "    dropped (" ^ Int.toString (length dropped) ^ "): " ^ names dropped ^ "\n");
fun mk c (id, name, sc) : student = {class = c, id = id, name = name, score = sc};

val _ = print "===== selection, ratio = 0.3 =====\n";

(* class A: 10 students, quota = ceil(0.3 * 10) = 3 *)
val _ = print "class A, 10 students: quota = ceil(0.3 * 10) = 3\n";
val _ = app showClass (selection 0.3
  [mk "A" ("01", "a1", 91.0), mk "A" ("02", "a2", 85.0), mk "A" ("03", "a3", 78.0),
   mk "A" ("04", "a4", 95.0), mk "A" ("05", "a5", 62.0), mk "A" ("06", "a6", 88.0),
   mk "A" ("07", "a7", 73.0), mk "A" ("08", "a8", 59.0), mk "A" ("09", "a9", 81.0),
   mk "A" ("10", "a10", 66.0)]);

(* class B: 5 students, ceil(1.5) = 2 -- rounded up *)
val _ = print "class B,  5 students: quota = ceil(1.5) = 2          (rounded up)\n";
val _ = app showClass (selection 0.3
  [mk "B" ("11", "b1", 70.0), mk "B" ("12", "b2", 90.0), mk "B" ("13", "b3", 40.0),
   mk "B" ("14", "b4", 55.0), mk "B" ("15", "b5", 99.0)]);

(* class C: 6 students, quota 2, but the cut-off score 85 is shared by 3 students -> all chosen *)
val _ = print "class C,  6 students: quota = ceil(1.8) = 2, cut-off score 85 is shared by 3 -> all 3 chosen\n";
val _ = app showClass (selection 0.3
  [mk "C" ("21", "c1", 92.0), mk "C" ("22", "c2", 85.0), mk "C" ("23", "c3", 85.0),
   mk "C" ("24", "c4", 85.0), mk "C" ("25", "c5", 70.0), mk "C" ("26", "c6", 60.0)]);

(* the file based part *)
val _ = print "===== students.csv -> total.csv + stulist.csv, ratio = 0.3 =====\n";
val _ = runSelection (0.3, "students.csv", "total.csv", "stulist.csv");

fun cat file =
  let val ins = TextIO.openIn file
      val s = TextIO.inputAll ins
      val _ = TextIO.closeIn ins
  in s end;
val _ = print ("--- total.csv ---\n" ^ cat "total.csv");
val _ = print ("--- stulist.csv ---\n" ^ cat "stulist.csv");
