use "heapify_solution.sml";

(* ---- helpers copied from the assignment driver ---- *)
fun split []  = ([], [])
  | split [x] = ([], [x])
  | split (x::y::L) =
      let val (A, B) = split L in (x::A, y::B) end;

fun listToTree ([] : int list) : tree = Empty
  | listToTree (x::l) =
      let val (l1, l2) = split l
      in Br(listToTree l1, x, listToTree l2) end;

fun trav (Br(t1, a, t2)) = trav t1 @ (a :: trav t2)
  | trav Empty = [];

(* ---- verification helpers ---- *)
fun insSort [] = []
  | insSort (x :: xs) =
      let fun ins ([] , acc) = rev (x :: acc)
            | ins (y :: ys, acc) = if x <= y then rev acc @ (x :: y :: ys) else ins (ys, y :: acc)
      in ins (insSort xs, []) end;

fun isHeap Empty = true
  | isHeap (Br(l, x, r)) =
      (case l of Empty => true | Br(_, y, _) => x <= y)
      andalso (case r of Empty => true | Br(_, z, _) => x <= z)
      andalso isHeap l andalso isHeap r;

fun size Empty = 0
  | size (Br(l, _, r)) = 1 + size l + size r;

fun depth Empty = 0
  | depth (Br(l, _, r)) = 1 + Int.max (depth l, depth r);

(* depth of the deepest swap made by swapDown, measured on the final tree *)
fun show L =
  let
    val t  = listToTree L
    val h  = heapify t
    val ok = isHeap h andalso size h = size t
             andalso insSort (trav h) = insSort (trav t)
    fun ints l = String.concatWith " " (map Int.toString l)
  in
    print ("input : " ^ ints L ^ "\n");
    print ("output: " ^ ints (trav h) ^ "\n");
    print ("inorder of input tree : " ^ ints (trav t) ^ "\n");
    print ("is minheap = " ^ Bool.toString ok
           ^ ",  size = " ^ Int.toString (size h)
           ^ ",  depth = " ^ Int.toString (depth h) ^ "\n\n")
  end;

(* ---- test cases ---- *)
val _ = show [5, 3, 8, 1, 9, 2, 7];
val _ = show [1, 2, 3, 4, 5, 6, 7];
val _ = show [7, 6, 5, 4, 3, 2, 1];
val _ = show [4, 4, 4, 4, 4, 4, 4];
val _ = show [~3, 0, 12, ~7, 5, 5, 100];
val _ = show [];
val _ = show [42];
val _ = show [3, 1, 2, 10, 1, 1, 1, 0, 9, 8, 7, 6, 5, 4, 3];

(* swapDown on its own, with an unsorted root over two minheaps *)
val _ = print ("swapDown([1,3] 5 [2,4]) = " ^
               String.concatWith " " (map Int.toString
                 (trav (swapDown (Br (Br (Empty, 1, Br (Empty, 3, Empty)), 5,
                                     Br (Br (Empty, 2, Empty), 4, Empty))))) ^ "\n\n");

(* treecompare on its own *)
fun tc a b = case treecompare (a, b) of LESS => "LESS" | EQUAL => "EQUAL" | GREATER => "GREATER";
val _ = print ("treecompare(1,2)  = " ^ tc (Br (Empty, 1, Empty)) (Br (Empty, 2, Empty)) ^ "\n");
val _ = print ("treecompare(2,1)  = " ^ tc (Br (Empty, 2, Empty)) (Br (Empty, 1, Empty)) ^ "\n");
val _ = print ("treecompare(2,2)  = " ^ tc (Br (Empty, 2, Empty)) (Br (Empty, 2, Empty)) ^ "\n");
val _ = print ("treecompare(E,2)  = " ^ tc Empty (Br (Empty, 2, Empty)) ^ "\n");
val _ = print ("treecompare(E,E)  = " ^ tc Empty Empty ^ "\n");
