# -*- coding: utf-8 -*-
import json
import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "educoder_assets")
OUT_DOCX = os.path.join(BASE_DIR, "函数式编程原理实验与作业报告-张泽臣.docx")


def set_run_font(run, cn_font="宋体", en_font="Times New Roman", size_pt=10.5, bold=False, color=None):
    run.font.name = en_font
    run._element.rPr.rFonts.set(qn("w:eastAsia"), cn_font)
    run.font.size = Pt(size_pt)
    run.bold = bold
    if color:
        run.font.color.rgb = RGBColor(*color)


def add_heading_cn(doc, text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14 if level == 1 else (10 if level == 2 else 6))
    p.paragraph_format.space_after = Pt(6 if level == 1 else 4)
    p.paragraph_format.keep_with_next = True
    if level == 1:
        p.style = doc.styles["Heading 1"]
        size, color = 16, (23, 54, 93)
    elif level == 2:
        p.style = doc.styles["Heading 2"]
        size, color = 13, (31, 78, 121)
    else:
        p.style = doc.styles["Heading 3"]
        size, color = 11.5, (47, 84, 150)
    run = p.add_run(text)
    set_run_font(run, cn_font="黑体", en_font="Calibri", size_pt=size, bold=True, color=color)
    return p


def add_body_p(doc, text, bold_prefix=None, space_after=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.25
    if bold_prefix:
        r0 = p.add_run(bold_prefix)
        set_run_font(r0, cn_font="黑体", en_font="Times New Roman", size_pt=10.5, bold=True)
    r = p.add_run(text)
    set_run_font(r, cn_font="宋体", en_font="Times New Roman", size_pt=10.5)
    return p


def add_code_block(doc, code_text):
    table = doc.add_table(rows=1, cols=1)
    table.autofit = True
    cell = table.cell(0, 0)
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F5F7FA"/>')
    cell._tc.get_or_add_tcPr().append(shading)
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="D0D7DE"/>'
        '<w:left w:val="single" w:sz="12" w:space="0" w:color="2F5496"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="D0D7DE"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="D0D7DE"/>'
        '</w:tcBorders>'
    )
    cell._tc.get_or_add_tcPr().append(tcBorders)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.1
    run = p.add_run(code_text.rstrip())
    set_run_font(run, cn_font="宋体", en_font="Consolas", size_pt=9)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def add_image_with_caption(doc, img_filename, caption, width_in=6.0):
    img_path = os.path.join(ASSETS_DIR, img_filename)
    if not os.path.exists(img_path):
        add_body_p(doc, f"[图片缺失: {img_filename}]")
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(img_path, width=Inches(width_in))

    cp = doc.add_paragraph()
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.paragraph_format.space_before = Pt(0)
    cp.paragraph_format.space_after = Pt(8)
    r = cp.add_run(caption)
    set_run_font(r, cn_font="宋体", en_font="Times New Roman", size_pt=9.5, color=(89, 89, 89))


def clean_desc(desc):
    lines = [ln.rstrip() for ln in desc.splitlines()]
    # Remove duplicate leading TOC lines like "任务描述\n任务描述"
    out = []
    started = False
    for ln in lines:
        s = ln.strip()
        if not started:
            if s in ("任务描述", "相关知识", "基本使用", "编程要求", ""):
                continue
            started = True
        if s == "开始你的任务吧，祝你成功！":
            continue
        out.append(ln)
    return "\n".join(out).strip()


def build_doc():
    doc = Document()

    # Page margins
    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.9)
        section.right_margin = Inches(0.9)

    # Normal style default
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    normal.font.size = Pt(10.5)

    # ===== Cover / Header =====
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(24)
    p_title.paragraph_format.space_after = Pt(8)
    r = p_title.add_run("函数式编程原理")
    set_run_font(r, cn_font="黑体", en_font="Calibri", size_pt=22, bold=True, color=(23, 54, 93))

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(16)
    r = p_sub.add_run("头歌平台课堂实验与图文作业汇总报告")
    set_run_font(r, cn_font="黑体", en_font="Calibri", size_pt=16, bold=True, color=(47, 84, 150))

    info_table = doc.add_table(rows=4, cols=2)
    info_table.alignment = WD_ALIGN_PARAGRAPH.CENTER
    info_rows = [
        ("课程课堂", "函数式编程原理 2026 秋季课堂 2"),
        ("姓    名", "张泽臣"),
        ("学    号", "U202315543"),
        ("任课教师", "郑然（华中科技大学）"),
    ]
    for idx, (k, v) in enumerate(info_rows):
        c0, c1 = info_table.rows[idx].cells
        c0.width = Inches(1.6)
        c1.width = Inches(3.8)
        for cell, txt, is_b in [(c0, k, True), (c1, v, False)]:
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            run = p.add_run(txt)
            set_run_font(run, cn_font="黑体" if is_b else "宋体", size_pt=11, bold=is_b)

    add_heading_cn(doc, "一、头歌平台实验完成情况总览", level=1)
    add_body_p(
        doc,
        "本报告包含头歌实践教学平台（函数式编程原理 2026 秋季课堂 2）中全部 4 个课堂实训实验（共 19 关，全部评测通过）以及 2 项图文作业（《1. ML编程入门》与《结课作业》）的完整题目、Standard ML 实现代码、理论分析与实验通过截图。"
    )
    add_image_with_caption(doc, "all_labs_overview.png", "图 0  头歌平台课堂实验全部完成总览（实验一 6/6、实验二 5/5、实验三 4/4、实验四 4/4）")

    # ===== Lab 1 =====
    with open(os.path.join(ASSETS_DIR, "lab1.json"), "r", encoding="utf-8") as f:
        lab1_stages = json.load(f)

    doc.add_page_break()
    add_heading_cn(doc, "二、实验一：初识 ML（6/6 全部通过）", level=1)
    add_image_with_caption(doc, "lab1_overview.png", "图 1-0  实验一：初识 ML 成绩与通关总览")
    for st in lab1_stages:
        add_heading_cn(doc, st["title"], level=2)
        add_body_p(doc, clean_desc(st["desc"]), bold_prefix="【题目描述】\n")
        add_body_p(doc, "", bold_prefix="【通过代码】")
        add_code_block(doc, st["code"])
        add_image_with_caption(doc, f"lab1_stage{st['stage']}.png", f"图 1-{st['stage']}  实验一 {st['title']} 评测通过截图")
        if st["stage"] == 6:
            add_body_p(
                doc,
                "不成立。反例：取 L1 = [\"a\", \"b\"]，L2 = [1]。则 zip(L1, L2) = [(\"a\", 1)]，进而 unzip(zip(L1, L2)) = ([\"a\"], [1]) ≠ (L1, L2)。原因是当 length(L1) ≠ length(L2) 时，zip 会按较短列表长度截断，丢失较长列表的多余元素。仅当 length(L1) = length(L2) 时，unzip(zip(L1, L2)) = (L1, L2) 恒成立（可通过对列表长度作结构归纳证明）。",
                bold_prefix="【思考题解答】"
            )

    # ===== Lab 2 =====
    lab2_stages = [
        {
            "stage": 1,
            "title": "第1关：oddP函数",
            "desc": "编写一个能测试奇数的小程序。函数 evenP 为偶数判断函数，即当且仅当该数为偶数时返回 true。试编写奇数判断函数 oddP: int -> bool（REQUIRES: n >= 0），当且仅当该数为奇数时返回 true。注意：代码不要调用函数 evenP 或 mod。",
            "code": """(* 输出一个bool *)
fun printBool (a:bool) = print(Bool.toString(a)^" "); 

(* 读取一个整数 *)
fun getInt () = Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);
 
(* oddP : int -> bool *)
(* REQUIRES: n >= 0 *)
(* ENSURES: if n is odd *)
(****   Begin      ****)
fun oddP (0) = false
  | oddP (1) = true
  | oddP (n) = oddP (n - 2);
(****   End      ****)

val m = getInt ();
printBool (oddP m);"""
        },
        {
            "stage": 2,
            "title": "第2关：divisibleByThree函数",
            "desc": "定义函数 divisibleByThree: int -> bool（REQUIRES: n >= 0），以使当 n 为 3 的倍数时，divisibleByThree n 为 true，否则为 false。注意：程序中不能使用取余函数 mod。",
            "code": """(* 输出一个bool *)
fun printBool (a:bool) = print(Bool.toString(a)^" "); 

(* 读取一个整数 *)
fun getInt () = Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);

(*****Begin*****)
fun divisibleByThree 0 = true
  | divisibleByThree 1 = false
  | divisibleByThree 2 = false
  | divisibleByThree n = divisibleByThree (n - 3);
(*****End*****)

val m = getInt ();
printBool (divisibleByThree m);"""
        },
        {
            "stage": 3,
            "title": "第3关：interleave函数",
            "desc": "编写函数 interleave: int list * int list -> int list，实现两个 int list 数据的合并，且两个 list 中的元素在结果中交替出现，直至其中一个 int list 数据结束，而另一个 int list 数据中的剩余元素则直接附加至结果数据的尾部。如：interleave([2],[4]) = [2,4]。",
            "code": """fun printInt (a:int) =
    print(Int.toString(a)^" ");

fun getInt () =
    Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);
    
fun printIntList ( [] ) = ()
  | printIntList ( x::xs ) = 
    let
\tval tmp = printInt(x)
    in
\tprintIntList(xs)
    end;

fun getIntList ( 0 ) = []
  | getIntList ( N:int) = getInt()::getIntList(N-1);

(*** Begin ***)
fun interleave ([], ys) = ys
  | interleave (xs, []) = xs
  | interleave (x::xs, y::ys) = x :: y :: interleave (xs, ys);
(*****End*****)

val L = getIntList(2);
val R = getIntList(6);
val O = interleave (L, R);
printIntList(O);"""
        },
        {
            "stage": 4,
            "title": "第4关：reverse函数",
            "desc": "编写函数 reverse 和 reverse2，函数类型均为 int list -> int list，功能均为实现表参数的逆序输出；函数 reverse 不能借助任何帮助函数；函数 reverse2 可以借助帮助函数，时间复杂度为 O(n)。",
            "code": """fun printInt (a:int) =
    print(Int.toString(a)^" ");

fun getInt () =
    Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);
    
fun printIntList ( [] ) = ()
  | printIntList ( x::xs ) = 
    let
\tval tmp = printInt(x)
    in
\tprintIntList(xs)
    end;

fun getIntList ( 0 ) = []
  | getIntList ( N:int) = getInt()::getIntList(N-1);

(*****Begin*****)
fun reverse [] = []
  | reverse (x::xs) = (reverse xs) @ [x];

fun reverse2 L =
    let
        fun revHelp ([], acc) = acc
          | revHelp (x::xs, acc) = revHelp (xs, x::acc)
    in
        revHelp (L, [])
    end;
(*****End*****)

val R = getIntList(5);
printIntList (reverse R);
printIntList (reverse2 R);"""
        },
        {
            "stage": 5,
            "title": "第5关：PrefixSum函数",
            "desc": "给定数组 A[1..n]，前缀和数组 PrefixSum[1..n] 定义为 PrefixSum[i] = A[0]+A[1]+...+A[i-1]。例如 PrefixSum [] = []，PrefixSum [5,4,2] = [5,9,11]，PrefixSum [5,6,7,8] = [5,11,18,26]。试编写：(1) PrefixSum: int list -> int list，要求 W(n) = O(n^2)；(2) fastPrefixSum: int list -> int list，要求 W(n) = O(n)。",
            "code": """fun printInt (a:int) =
    print(Int.toString(a)^" ");

fun getInt () =
    Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);
    
fun printIntList ( [] ) = ()
  | printIntList ( x::xs ) = 
    let
\tval tmp = printInt(x)
    in
\tprintIntList(xs)
    end;

fun getIntList ( 0 ) = []
  | getIntList ( N:int) = getInt()::getIntList(N-1);

(*****Begin*****)
fun addAll (a, []) = []
  | addAll (a, x::xs) = (a + x) :: addAll (a, xs);

fun PrefixSum [] = []
  | PrefixSum (x::xs) = x :: addAll (x, PrefixSum xs);

fun fastPrefixSum L =
    let
        fun helper ([], _) = []
          | helper (x::xs, acc) = (x + acc) :: helper (xs, x + acc)
    in
        helper (L, 0)
    end;
(*****End*****)

val L = getIntList(3);
printIntList (PrefixSum L);
printIntList (fastPrefixSum L);"""
        },
    ]

    doc.add_page_break()
    add_heading_cn(doc, "三、实验二：递归与表操作（5/5 全部通过）", level=1)
    add_image_with_caption(doc, "lab2_overview.png", "图 2-0  实验二成绩与通关总览")
    for st in lab2_stages:
        add_heading_cn(doc, st["title"], level=2)
        add_body_p(doc, st["desc"], bold_prefix="【题目描述】\n")
        add_body_p(doc, "", bold_prefix="【通过代码】")
        add_code_block(doc, st["code"])
        add_image_with_caption(doc, f"lab2_stage{st['stage']}.png", f"图 2-{st['stage']}  实验二 {st['title']} 评测通过截图")

    # ===== Lab 3 =====
    lab3_stages = [
        {
            "stage": 1,
            "title": "第1关：listToTree",
            "desc": "编写函数 listToTree: int list -> tree，将一个表转换成一棵平衡树。要求：调用课堂上讲解的 split 函数，list 的第一个元素为 root。",
            "code": """fun printInt (a:int) =
    print(Int.toString(a)^" ");

fun getInt () =
    Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);
    
fun printIntList ( [] ) = ()
  | printIntList ( x::xs ) = 
    let
\tval tmp = printInt(x)
    in
\tprintIntList(xs)
    end;

fun getIntList ( 0 ) = []
  | getIntList ( N:int) = getInt()::getIntList(N-1);

fun split [ ]  = ([ ], [ ]) 
    | split [x] = ([ ], [x])
    | split (x::y::L) =
\tlet val (A, B) =split L
\tin (x::A, y::B) \t
\tend;

datatype tree = Empty | Br of tree * int * tree; 
fun trav(Br(t1,a,t2)) = trav(t1)@(a::trav(t2))
    |trav empty = [];
(*BEGIN*)
fun listToTree ([] : int list) : tree = Empty
  | listToTree (x::l) =
    let val (l1, l2) = split l
    in Br(listToTree l1, x, listToTree l2)
    end;
(*END*)
val L = getIntList(7);
printIntList (trav(listToTree L));""",
            "note": None
        },
        {
            "stage": 2,
            "title": "第2关：revT",
            "desc": "编写函数 revT: tree -> tree，对树进行反转，使 trav(revT t) = reverse(trav t)（trav 为树的中序遍历函数）。假设输入参数为一棵平衡二叉树，验证程序的正确性，并分析该函数的执行性能（work 和 span）。",
            "code": """fun printInt (a:int) =
    print(Int.toString(a)^" ");

fun getInt () =
    Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);
    
fun printIntList ( [] ) = ()
  | printIntList ( x::xs ) = 
    let
\tval tmp = printInt(x)
    in
\tprintIntList(xs)
    end;

fun getIntList ( 0 ) = []
  | getIntList ( N:int) = getInt()::getIntList(N-1);

fun split [ ]  = ([ ], [ ]) 
    | split [x] = ([ ], [x])
    | split (x::y::L) =
\tlet val (A, B) =split L
\tin (x::A, y::B) \t
\tend;

datatype tree = Empty | Br of tree * int * tree; 

fun trav(Br(t1,a,t2)) = trav(t1)@(a::trav(t2))
    |trav empty = [];

(*BEGIN*)
fun listToTree ([] : int list) : tree = Empty
  | listToTree (x::l) =
    let val (l1, l2) = split l
    in Br(listToTree l1, x, listToTree l2)
    end;

fun revT (Empty : tree) : tree = Empty
  | revT (Br(t1, a, t2)) = Br(revT t2, a, revT t1);
(*END*)

val L = getIntList(7);
printIntList (trav(revT(listToTree L)));""",
            "note": "正确性证明（结构归纳）：基例 t = Empty 时，trav(revT Empty) = trav Empty = [] = reverse [] = reverse(trav Empty)。归纳步骤：假设对 t1, t2 成立，则 trav(revT(Br(t1,a,t2))) = trav(Br(revT t2, a, revT t1)) = trav(revT t2) @ [a] @ trav(revT t1) = reverse(trav t2) @ [a] @ reverse(trav t1) = reverse(trav t1 @ (a :: trav t2)) = reverse(trav(Br(t1,a,t2)))。性能分析（设平衡树节点数为 n，高度 d = O(log n)）：Work 满足 W(n) = 2W(n/2) + O(1) = O(n)；Span（左右子树可并行反转）满足 S(n) = S(n/2) + O(1) = O(log n)。"
        },
        {
            "stage": 3,
            "title": "第3关：binarySearch",
            "desc": "编写函数 binarySearch: tree * int -> bool。当输入参数 1 为有序树（二叉搜索树）时，如果树中包含值为参数 2 的节点，则返回 true；否则返回 false。要求：程序中使用系统提供的 Int.compare，不要使用 <, =, >。",
            "code": """fun printBool (a:bool) = 
    print(Bool.toString(a)^" "); 

fun printInt (a:int) =
    print(Int.toString(a)^" ");

fun getInt () =
    Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);
    
fun printIntList ( [] ) = ()
  | printIntList ( x::xs ) = 
    let
\tval tmp = printInt(x)
    in
\tprintIntList(xs)
    end;

fun getIntList ( 0 ) = []
  | getIntList ( N:int) = getInt()::getIntList(N-1);

fun split [ ]  = ([ ], [ ]) 
    | split [x] = ([ ], [x])
    | split (x::y::L) =
\tlet val (A, B) =split L
\tin (x::A, y::B) \t
\tend;

datatype tree = Empty | Br of tree * int * tree; 

fun trav(Br(t1,a,t2)) = trav(t1)@(a::trav(t2))
    |trav empty = [];

(*BEGIN*)
fun listToTree ([] : int list) : tree = Empty
  | listToTree (x::l) =
    let val (l1, l2) = split l
    in Br(listToTree l1, x, listToTree l2)
    end;

fun binarySearch (Empty : tree, _ : int) : bool = false
  | binarySearch (Br(t1, x, t2), v) =
    case Int.compare(v, x) of
        EQUAL => true
      | LESS => binarySearch(t1, v)
      | GREATER => binarySearch(t2, v);
(*END*)

val L = getIntList(7);
val h= getInt();
printBool(binarySearch((listToTree L), h));""",
            "note": None
        },
        {
            "stage": 4,
            "title": "第4关：heapify",
            "desc": "一棵 minheap 树定义为：t is Empty；或 t is Node(L, x, R)，其中 L, R 均为 minheap 且 value(L), value(R) >= x。\n（1）编写函数 treecompare: tree * tree -> order，SwapDown: tree -> tree，以及 heapify: tree -> tree；\n（2）分析 SwapDown 和 heapify 两个函数的 work 和 span。",
            "code": """fun printInt (a:int) =
    print(Int.toString(a)^" ");

fun getInt () =
    Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);
    
fun printIntList ( [] ) = ()
  | printIntList ( x::xs ) = 
    let
\tval tmp = printInt(x)
    in
\tprintIntList(xs)
    end;

fun getIntList ( 0 ) = []
  | getIntList ( N:int) = getInt()::getIntList(N-1);

fun split [ ]  = ([ ], [ ]) 
    | split [x] = ([ ], [x])
    | split (x::y::L) =
\tlet val (A, B) =split L
\tin (x::A, y::B) \t
\tend;

datatype tree = Empty | Br of tree * int * tree; 

fun trav(Br(t1,a,t2)) = trav(t1)@(a::trav(t2))
    |trav empty = [];

fun listToTree ([] : int list) : tree = Empty
  | listToTree (x::l) = let val (l1, l2) = split l
    \tin Br(listToTree l1, x, listToTree l2)
  end;

(*begin*)
fun treecompare (Empty, Empty) = EQUAL
  | treecompare (Empty, _)     = GREATER
  | treecompare (_, Empty)     = LESS
  | treecompare (Br(_, x, _), Br(_, y, _)) =
      if x < y then LESS else if x > y then GREATER else EQUAL;

fun SwapDown Empty = Empty
  | SwapDown (t as Br(t1, x, t2)) =
      let
        val (small, large) =
          case treecompare (t1, t2) of
            GREATER => (t2, t1)
          | _       => (t1, t2)
      in
        case small of
          Empty => t
        | Br(sl, y, sr) =>
            if x <= y then t
            else Br(SwapDown (Br(sl, x, sr)), y, large)
      end;

fun heapify Empty = Empty
  | heapify (Br(t1, x, t2)) = SwapDown (Br(heapify t1, x, heapify t2));
(*end*)

val L = getIntList(7);
printIntList (trav(heapify(listToTree L)));""",
            "note": "设输入为包含 n 个节点、高度 d = O(log n) 的平衡二叉树：\n(1) SwapDown：每次沿较小子树的单条路径向下递归 1 层，最坏下降 d 层，因此 W_SwapDown(n) = O(d) = O(log n)，S_SwapDown(n) = O(d) = O(log n)。\n(2) heapify：先递归对左右子树建堆，再对根节点调用一次 SwapDown。Work 满足 W_heapify(n) = 2 W_heapify(n/2) + O(log n) = O(n)（由主定理或按层求和 ∑ 2^k · (d - k) = O(n)）；Span（左右子树建堆可并行）满足 S_heapify(n) = S_heapify(n/2) + O(log n) = O(log^2 n)。"
        },
    ]

    doc.add_page_break()
    add_heading_cn(doc, "四、实验三：二叉树与堆（4/4 全部通过）", level=1)
    add_image_with_caption(doc, "lab3_overview.png", "图 3-0  实验三成绩与通关总览")
    for st in lab3_stages:
        add_heading_cn(doc, st["title"], level=2)
        add_body_p(doc, st["desc"], bold_prefix="【题目描述】\n")
        add_body_p(doc, "", bold_prefix="【通过代码】")
        add_code_block(doc, st["code"])
        add_image_with_caption(doc, f"lab3_stage{st['stage']}.png", f"图 3-{st['stage']}  实验三 {st['title']} 评测通过截图")
        if st["note"]:
            add_body_p(doc, st["note"], bold_prefix="【正确性与性能分析】\n")

    # ===== Lab 4 =====
    lab4_stages = [
        {
            "stage": 1,
            "title": "第1关：thenAddOne",
            "desc": "编写函数 thenAddOne，要求：1. 函数类型为 ((int -> int) * int) -> int；2. 功能为将一个整数通过函数变换（如翻倍、求平方或求阶乘）后再加 1。",
            "code": """fun printInt (a:int) =
    print(Int.toString(a)^"\\n");

fun getInt () =
    Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);

fun printIntList ( [] ) = ()
  | printIntList ( x::xs ) = 
    let
\tval tmp = printInt(x)
    in
\tprintIntList(xs)
    end;

fun getIntList ( 0 ) = []
  | getIntList ( N:int) = getInt()::getIntList(N-1);
    
(***   Begin    ***)
fun thenAddOne (f, n) = f n + 1;
(***\tEnd\t\t***)
fun double i = 2 * i;
fun factorial 0 = 1
  | factorial n = n * factorial (n-1);

val x = getInt ();
printInt(thenAddOne(double, x) + thenAddOne(factorial,x));""",
            "note": None
        },
        {
            "stage": 2,
            "title": "第2关：mapList",
            "desc": "编写函数 mapList，要求：1. 函数类型为 (('a -> 'b) * 'a list) -> 'b list；2. 功能为实现整数集的数学变换（如翻倍、求平方或求阶乘）。",
            "code": """fun printInt (a:int) =
    print(Int.toString(a)^"\\n");

fun getInt () =
    Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);

fun printIntList ( [] ) = ()
  | printIntList ( x::xs ) = 
    let
\tval tmp = printInt(x)
    in
\tprintIntList(xs)
    end;

fun getIntList ( 0 ) = []
  | getIntList ( N:int) = getInt()::getIntList(N-1);
    
(***   Begin    ***)
fun mapList (_, []) = []
  | mapList (f, x::xs) = f x :: mapList (f, xs);
(***\tEnd\t\t***)
fun double i = 2 * i;
fun square 0 = 0
  | square n = square (n-1) + double n -1;

val x = getIntList (5);
printIntList(mapList(double, x) @ mapList(square,x));""",
            "note": None
        },
        {
            "stage": 3,
            "title": "第3关：mapListx",
            "desc": "编写函数 mapListx，要求：1. 函数类型为 ('a -> 'b) -> ('a list -> 'b list)；2. 功能为实现整数集的数学变换；3. 比较函数 mapListx 和 mapList，分析、体会它们有什么不同。",
            "code": """fun printInt (a:int) =
    print(Int.toString(a)^"\\n");

fun getInt () =
    Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);

fun printIntList ( [] ) = ()
  | printIntList ( x::xs ) = 
    let
\tval tmp = printInt(x)
    in
\tprintIntList(xs)
    end;

fun getIntList ( 0 ) = []
  | getIntList ( N:int) = getInt()::getIntList(N-1);
    
(***   Begin    ***)
fun mapListx _ [] = []
  | mapListx f (x::xs) = f x :: mapListx f xs;
(***\tEnd\t\t***)
fun double i = 2 * i;
fun square 0 = 0
  | square n = square (n-1) + double n -1;

val x = getIntList (5);
printIntList((mapListx double x) @ (mapListx square x));""",
            "note": "mapList 采用非柯里化（uncurried）形式，接收一个二元组 (f, L)，必须一次性提供变换函数和列表两个参数；而 mapListx 采用柯里化（curried）形式，先接收函数 f: 'a -> 'b，返回一个新的列表变换函数 'a list -> 'b list，支持部分应用（partial application），例如 val doubleList = mapListx double，更便于函数组合与复用。"
        },
        {
            "stage": 4,
            "title": "第4关：exists and forall",
            "desc": "编写函数 exists: ('a -> bool) -> 'a list -> bool 和 forall: ('a -> bool) -> 'a list -> bool。对谓词 p 和列表 L：若存在 x ∈ L 使 p x = true，则 exists p L =>* true，否则 false；若对所有 x ∈ L 均有 p x = true，则 forall p L =>* true，否则 false。",
            "code": """fun printInt (a:int) =
    print(Int.toString(a)^"\\n");

fun getInt () =
    Option.valOf (TextIO.scanStream (Int.scan StringCvt.DEC) TextIO.stdIn);

fun printIntList ( [] ) = ()
  | printIntList ( x::xs ) = 
    let
\tval tmp = printInt(x)
    in
\tprintIntList(xs)
    end;

fun getIntList ( 0 ) = []
  | getIntList ( N:int) = getInt()::getIntList(N-1);

fun printBool (a:bool) =
    print(Bool.toString(a)^"\\n");

(***   Begin    ***)
fun exists _ [] = false
  | exists p (x::xs) = p x orelse exists p xs;

fun forall _ [] = true
  | forall p (x::xs) = p x andalso forall p xs;
(***\tEnd\t\t***)
fun isOdd 0 = false
  | isOdd 1 = true
  | isOdd n = isOdd (n-2);
  
val x = getIntList (5);
printBool((exists isOdd x) andalso (forall isOdd x));""",
            "note": None
        },
    ]

    doc.add_page_break()
    add_heading_cn(doc, "五、实验四：高阶函数应用（4/4 全部通过）", level=1)
    add_image_with_caption(doc, "lab4_overview.png", "图 4-0  实验四成绩与通关总览")
    for st in lab4_stages:
        add_heading_cn(doc, st["title"], level=2)
        add_body_p(doc, st["desc"], bold_prefix="【题目描述】\n")
        add_body_p(doc, "", bold_prefix="【通过代码】")
        add_code_block(doc, st["code"])
        add_image_with_caption(doc, f"lab4_stage{st['stage']}.png", f"图 4-{st['stage']}  实验四 {st['title']} 评测通过截图")
        if st["note"]:
            add_body_p(doc, st["note"], bold_prefix="【对比分析】")

    # ===== Common Homework 1: 1. ML编程入门 =====
    doc.add_page_break()
    add_heading_cn(doc, "六、图文作业 1：1. ML编程入门", level=1)

    add_heading_cn(doc, "题目 1：模式匹配分析", level=2)
    add_body_p(
        doc,
        "假设 x 为 int 类型，下列模式能否与类型为 int list 的 L 匹配成功？如果匹配不成功，指出该模式的类型。\n(1) x::L    (2) x::(y::L)    (3) (x::y)::L    (4) [x,y]",
        bold_prefix="【题目】\n"
    )
    add_body_p(
        doc,
        "(1) x::L：类型匹配（模式类型为 int list）。当待匹配的 int list 非空（长度 ≥ 1）时匹配成功；当待匹配表为 [] 时运行期匹配失败。\n"
        "(2) x::(y::L)：类型匹配（模式类型为 int list，其中 y: int，尾部为 int list）。当待匹配的 int list 长度 ≥ 2 时匹配成功；否则运行期匹配失败。\n"
        "(3) (x::y)::L：不能匹配成功（类型不匹配）。因 x: int，故 x::y 的类型为 int list，从而 (x::y)::L 的类型为 (int list) list（即 int list list），与 int list 类型冲突。\n"
        "(4) [x,y]：类型匹配（模式类型为 int list，其中 y: int）。当待匹配的 int list 长度恰好为 2 时匹配成功；否则运行期匹配失败。",
        bold_prefix="【解答】\n"
    )

    add_heading_cn(doc, "题目 2：模式构造", level=2)
    add_body_p(
        doc,
        "试写出与下列表述相对应的模式，如果没有模式与其对应，试说明原因。\n"
        "(1) list of length 3\n"
        "(2) lists of length 2 or 3\n"
        "(3) Non-empty lists of pairs\n"
        "(4) Pairs with both components being non-empty lists",
        bold_prefix="【题目】\n"
    )
    add_body_p(
        doc,
        "(1) [a, b, c]（或 a::b::c::[]）\n"
        "(2) 没有单一模式与其对应。原因：Standard ML 的模式语法不支持“或模式（or-pattern）”，单个模式只能匹配固定长度的列表（如 [a, b] 或 [a, b, c]）或长度至少为 k 的列表（如 a::b::_），无法用单个模式同时精确匹配长度为 2 或 3 的列表，必须拆分为两条模式分支 [a, b] 和 [a, b, c]。\n"
        "(3) (a, b)::xs（或 (_, _)::_）\n"
        "(4) (x::xs, y::ys)（或 (_::_, _::_)）",
        bold_prefix="【解答】\n"
    )

    add_heading_cn(doc, "题目 3：作用域与求值分析", level=2)
    add_body_p(
        doc,
        "分析下述程序段（左边括号内为标注的行号），试问：第 4 行中的 x、第 5 行中的 m 和第 6 行中的 x 的声明绑定的类型和值分别为什么？第 13 行表达式 assemble(x,3.0) 计算的结果是什么？",
        bold_prefix="【题目】\n"
    )
    add_code_block(
        doc,
        """(1)    val x:int = 3
(2)    val temp:int = x + 1
(3)    fun assemble(x:int, y:real):int =
(4)            let val g:real = let val x:int = 2
(5)                                 val m:real = 6.2 * (real x)
(6)                                 val x:int = 9001
(7)                                 val y:real = m * y
(8)                             in y - m
(9)                             end
(10)        in    x + (trunc g)
(11)        end
(12)
(13)    val z = assemble(x,3.0)"""
    )
    add_body_p(
        doc,
        "1. 各声明绑定的类型和值：\n"
        "   - 第 4 行中的 x：类型为 int，值为 2；\n"
        "   - 第 5 行中的 m：类型为 real，值为 6.2 * (real 2) = 6.2 * 2.0 = 12.4；\n"
        "   - 第 6 行中的 x：类型为 int，值为 9001（在内层 let 块中遮蔽第 4 行的 x，作用域仅到第 9 行 end 为止）。\n"
        "2. 第 13 行 assemble(x, 3.0) 的计算过程与结果：\n"
        "   - 实参 x = 3（来自第 1 行），y = 3.0；\n"
        "   - 内层 let 中：m = 12.4，第 7 行 y = m * y = 12.4 * 3.0 = 37.2，第 8 行 y - m = 37.2 - 12.4 = 24.8，故第 4 行 g = 24.8；\n"
        "   - 第 10 行中的 x 指向第 3 行的形参 x = 3（内层 x = 9001 已离开作用域），trunc g = trunc 24.8 = 24；\n"
        "   - 因此 x + (trunc g) = 3 + 24 = 27，即 val z = 27 : int。",
        bold_prefix="【解答】\n"
    )

    add_heading_cn(doc, "题目 4：代码错误分析", level=2)
    add_body_p(doc, "指出下列代码的错误：", bold_prefix="【题目】")
    add_code_block(
        doc,
        """(* pi: real *)
val pi: real = 3.14159;

(* fact: int -> int *)
fun fact(0: int) :int = 1
 |  fact n = n * (fact(n-1));

(* f: int -> in t*)
fun f(3:int):int = 9
  f n = 4;

(* circ: real -> real *)
fun circ(r:real): real = 2 * pi * r

(* semicirc: real -> real *)
fun semicirc: real = pie * r

(* area: real -> real *)
fun area(r:int):real = pi * r * r"""
    )
    add_body_p(
        doc,
        "1. val pi: real = 3.14159; —— 正确。\n"
        "2. fun fact(0: int) :int = 1 | fact n = n * (fact(n-1)); —— 语法与类型正确（注：仅对 n >= 0 终止，若输入负数将无限递归）。\n"
        "3. fun f(3:int):int = 9 / f n = 4; —— 语法错误：第二个子句前缺少分支分隔符 '|'，应改为：fun f(3:int):int = 9 | f n = 4;（此外注释中 'in t' 应为 'int'）。\n"
        "4. fun circ(r:real): real = 2 * pi * r —— 类型错误：字面量 2 为 int 类型，不能直接与 real 类型的 pi 和 r 相乘（SML 无隐式数值类型转换），应改为 2.0 * pi * r。\n"
        "5. fun semicirc: real = pie * r —— 存在三处错误：① 缺少形参 (r: real)；② 变量名 pie 拼写错误（未定义），应为 pi；③ r 为未绑定标识符。应改为：fun semicirc(r:real): real = pi * r。\n"
        "6. fun area(r:int):real = pi * r * r —— 类型错误：参数 r 声明为 int（且与注释 real -> real 不符），不能直接与 real 类型的 pi 相乘。应改为：fun area(r:real): real = pi * r * r（若需保留 int 参数，则应写为 pi * (real r) * (real r)）。",
        bold_prefix="【解答】\n"
    )

    add_heading_cn(doc, "题目 5：斐波那契函数执行性能分析", level=2)
    add_body_p(doc, "分析下面两个斐波那契函数的执行性能：", bold_prefix="【题目】")
    add_code_block(
        doc,
        """fun fib n = if n <= 2 then 1 else fib(n-1) + fib(n-2);

fun fibber(0:int):int * int = (1,1)
 |  fibber(n:int):int * int = let val (x:int, y:int) = fibber(n-1)
                              in (y, x+y)
                              end"""
    )
    add_body_p(
        doc,
        "1. fib n：\n"
        "   - 每次递归分支产生两个子调用 fib(n-1) 与 fib(n-2)，存在大量重复子问题计算；\n"
        "   - Work（总计算量/串行时间复杂度）：W(n) = W(n-1) + W(n-2) + O(1) = O(φ^n) ≈ O(1.618^n)，为指数级，n 较大时运行极慢；\n"
        "   - Span（并行关键路径长度）：S(n) = max(S(n-1), S(n-2)) + O(1) = O(n)；递归调用栈深度为 O(n)。\n"
        "2. fibber n：\n"
        "   - 通过返回相邻两项组成的二元组 (F_n, F_{n+1})，每次仅需一次线性递归调用 fibber(n-1)，彻底消除了重复计算；\n"
        "   - Work（总计算量/串行时间复杂度）：W(n) = W(n-1) + O(1) = O(n)，为线性级；\n"
        "   - Span：S(n) = O(n)，调用栈深度为 O(n)。\n"
        "结论：fibber 将时间复杂度从指数级 O(φ^n) 降低到线性级 O(n)，性能远优于朴素递归的 fib。",
        bold_prefix="【解答】\n"
    )

    # ===== Common Homework 2: 结课作业 =====
    doc.add_page_break()
    add_heading_cn(doc, "七、图文作业 2：结课作业", level=1)

    add_heading_cn(doc, "题目 1：比较 take 与 rtake 的异同点", level=2)
    add_body_p(doc, "从功能和性能两方面比较下列两个函数的异同点：", bold_prefix="【题目】")
    add_code_block(
        doc,
        """fun take([ ], i) = [ ]
  | take(x::xs, i) = if i > 0
                     then x::take(xs, i-1)
                     else [ ];

fun rtake ([ ], _, taken) = taken
  | rtake (x::xs, i, taken) = if i > 0
                              then rtake(xs, i-1, x::taken)
                              else taken;"""
    )
    add_body_p(
        doc,
        "1. 功能方面：\n"
        "   - 相同点：二者均从输入列表头部依次取出前 i 个元素（当 i ≤ 0 时不取元素；当 i 大于表长 n 时取出全部 n 个元素）。\n"
        "   - 不同点：take(L, i) 仅需两个参数，返回的前 i 个元素保持原列表顺序（正序）；rtake(L, i, taken) 额外引入累加器参数 taken，每步用 x::taken 头插，因此返回的是取出的前 i 个元素的逆序与 taken 拼接的结果，即 rev(take(L, i)) @ taken（当 taken = [] 时，返回前 i 个元素的逆序）。\n"
        "2. 性能方面：\n"
        "   - 相同点：二者的时间复杂度（Work）均为 O(min(n, i))，均对列表进行线性遍历。\n"
        "   - 不同点：take 不是尾递归，递归返回后仍需执行 x::(...) 构造表头，调用栈空间复杂度为 O(min(n, i))；rtake 是尾递归（tail-recursive），递归调用是整个分支的最后一步操作，编译器可进行尾调用优化（TCO），额外调用栈空间复杂度仅为 O(1)，空间开销更小、不易栈溢出，实际运行效率更高。",
        bold_prefix="【解答】\n"
    )

    add_heading_cn(doc, "题目 2：nextperm[3,2,4,1] 计算过程推导", level=2)
    add_body_p(doc, "定义如下三个函数，求调用 nextperm[3,2,4,1] 的计算结果，并用“=>”详细描述其计算过程：", bold_prefix="【题目】")
    add_code_block(
        doc,
        """fun hd (x::_) = x;
fun next(xlist, y::ys) : int list =
        if hd xlist < y
        then next(y::xlist, ys)
        else let fun swap [x] = y::x::ys
                   | swap (x::xk::xs) = if xk > y
                                        then x::swap(xk::xs)
                                        else (y::xk::xs)@(x::xs)
             in swap (xlist)
             end;
fun nextperm(y::ys) = next ([y], ys);"""
    )
    add_body_p(
        doc,
        "计算过程如下：\n"
        "nextperm [3, 2, 4, 1]\n"
        "=> next ([3], [2, 4, 1])\n"
        "=> if hd [3] < 2 then next (2::[3], [4, 1]) else let fun swap ... in swap [3] end\n"
        "=> if 3 < 2 then next (2::[3], [4, 1]) else let fun swap ... in swap [3] end\n"
        "=> if false then next (2::[3], [4, 1]) else let fun swap ... in swap [3] end\n"
        "=> let fun swap [x] = 2::x::[4, 1] | swap (x::xk::xs) = ... in swap [3] end\n"
        "=> swap [3]\n"
        "=> 2 :: 3 :: [4, 1]\n"
        "=> 2 :: [3, 4, 1]\n"
        "=> [2, 3, 4, 1]\n\n"
        "因此，nextperm [3, 2, 4, 1] 的计算结果为 [2, 3, 4, 1]。",
        bold_prefix="【解答】\n"
    )

    add_heading_cn(doc, "题目 3：快速排序 quickSort 与 partition 实现", level=2)
    add_body_p(
        doc,
        "根据分治法原理编写快速排序函数 quickSort: int list -> int list 与分区函数 partition: int list * int list * int list -> int list（其中 partition 的三个参数分别表示：待分区的表，小于 a 的表，大于或等于 a 的表）。",
        bold_prefix="【题目】\n"
    )
    add_body_p(doc, "", bold_prefix="【解答代码】")
    add_code_block(
        doc,
        """(* quickSort : int list -> int list *)
(* partition : int list * int list * int list -> int list *)
fun quickSort ([] : int list) : int list = []
  | quickSort [x] = [x]
  | quickSort (a::bs) =
      let
          fun partition ([], left, right) : int list =
                quickSort left @ (a :: quickSort right)
            | partition (x::xs, left, right) =
                if x < a
                then partition (xs, x::left, right)
                else partition (xs, left, x::right)
      in
          partition (bs, [], [])
      end;"""
    )

    add_heading_cn(doc, "题目 4：编写高阶树过滤函数 treeFilter", level=2)
    add_body_p(
        doc,
        "编写函数 treeFilter: ('a -> bool) -> 'a tree -> 'a option tree，将树中满足条件 P（'a -> bool）的节点封装成 option 类型保留（SOME x），否则替换成 NONE。",
        bold_prefix="【题目】\n"
    )
    add_body_p(doc, "", bold_prefix="【解答代码】")
    add_code_block(
        doc,
        """datatype 'a tree = Empty | Node of 'a tree * 'a * 'a tree;

(* treeFilter : ('a -> bool) -> 'a tree -> 'a option tree *)
fun treeFilter _ Empty = Empty
  | treeFilter P (Node(L, x, R)) =
      if P x
      then Node(treeFilter P L, SOME x, treeFilter P R)
      else Node(treeFilter P L, NONE, treeFilter P R);"""
    )

    doc.save(OUT_DOCX)
    print("Successfully generated:", OUT_DOCX)


if __name__ == "__main__":
    build_doc()
