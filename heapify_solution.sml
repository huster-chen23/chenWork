(* Solution only: datatype + treecompare + swapDown + heapify.
   Shared by the test / perf scripts so they do not touch stdin. *)

datatype tree = Empty | Br of tree * int * tree;

(* treecompare : tree * tree -> order
   Compares the root values of two trees.  An empty tree has no root,
   so it is treated as +infinity (it is "larger" than any real value). *)
fun treecompare (Empty, Empty) = EQUAL
  | treecompare (Empty, _)     = GREATER
  | treecompare (_, Empty)     = LESS
  | treecompare (Br(_, x, _), Br(_, y, _)) =
      if x < y then LESS else if x > y then GREATER else EQUAL;

(* swapDown : tree -> tree
   REQUIRES both subtrees of t are minheaps
   ENSURES  the result is a minheap containing exactly the elements of t *)
fun swapDown Empty = Empty
  | swapDown (t as Br(t1, x, t2)) =
      let
        (* the child with the smaller root, and the other one *)
        val (small, large) =
          case treecompare (t1, t2) of
            GREATER => (t2, t1)
          | _       => (t1, t2)
      in
        case small of
          Empty => t                          (* both children empty: done *)
        | Br(sl, y, sr) =>
            if x <= y then t                  (* heap order already holds *)
            else Br(swapDown (Br(sl, x, sr)), y, large)
      end;

(* heapify : tree -> tree
   Returns a minheap with exactly the elements of t. *)
fun heapify Empty = Empty
  | heapify (Br(t1, x, t2)) = swapDown (Br(heapify t1, x, heapify t2));
