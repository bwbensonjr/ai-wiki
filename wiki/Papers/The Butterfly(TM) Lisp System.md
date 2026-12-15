---
entities:
- '[[Meta/Entities/Paper]]'
title: The Butterfly(TM) Lisp System
authors:
- Seth A. Steinberg
- Don Allen
- Laura Bagnall
- Curtis Scott
year: 1986
zotero_item: zotero:8071846/RAFHMEPU
source_url: https://aaaiprodmenu.wpengine.com/papers/00730-aaai86-122-the-butterfly-tm-lisp-system/
---
# The Butterfly(TM) Lisp System

By [[People/Seth A. Steinberg]], [[People/Don Allen]], [[People/Laura Bagnall]], [[People/Curtis Scott]]. Affiliations: [[Organizations/Bolt, Beranek and Newman]]. In [[Conferences/AAAI 1986]], pp. 730-734.

Topics: [[Concepts/Parallel symbolic computing]], [[Concepts/Programming Languages]].

## Contribution

**Futures and task distribution, pp. 730-732.** The authors describe a Common Lisp environment derived from C Scheme for BBN's shared-memory multiprocessor. A future names the result of a computation that can proceed concurrently, with a task waiting if it needs the value before it is ready. Allocating work and data across processors lets Lisp programs share a heap. The paper contrasts this arrangement with the Uniform System model of splitting independent loop iterations.

**Garbage collection and user interface, pp. 732-734.** The system uses a parallel stop-and-copy collector. Processors exchange partitions of new space for scanning and copying. A separate Lisp machine hosts interaction windows and a system display. The authors describe a system under development and identify Common Lisp compatibility and debugging as ongoing work.

Source: [[Sources/The Butterfly(TM) Lisp System]].

## Supplied citation

Zotero item title: The Butterfly(TM) Lisp System

Zotero author field: Don Allen Seth Steinberg

The PDF supplies the publication year, venue, and full author byline.

## Linked references

- [[Papers/Implementation of Multilisp - Lisp on a Multiprocessor]].
- [[Papers/Multilisp - A Language for Concurrent Symbolic Computation]].
- [[Papers/MultiTrash - A Parallel Garbage Collector for MultiScheme]].

## References

- 1 Bolt, Beranek and Newman Laboratories Butterfly Parallel Processor Overview Bolt, Beranek and Newman Cambridge Massachusetts December, 1985
- 2 Crowther, W., Goodhue, J., Starr, R., Milliken, W., Blackadar, T. Performance Measurements on a 128-Node Butterfly Parallel Processor Internal Bolt, Beranek and Newman Laboratories Paper

- 3 Crowther, W.

The Uniform System Approach to Programming the Butterfly Parallel

Processor Internal Bolt, Beranek and Newman Laboratories Paper December 1985

- 4 Abelson, H. et al.

The Revised Revised Report on Scheme, or An UnCommon Lisp AI Memo 848, M.I.T. Artificial Intelligence Laboratory Cambridge, Massachusetts August 1985

- 5 Halstead, R. Implementation of Multilisp: Lisp on a Multiprocessor ACM Symposium on Lisp and Functional Programming Austin, Texas August 1984

- 6 Halstead, R.

Multilisp: A Language for Concurrent Symbolic Computation ACM Transactions on Programming Languages and Systems October 1985

- 7 Gupta, A. Talk at MIT March, 1986
- 8 Douglass, R. A Qualitative Assessment of Parallelism in Expert Systems EEE Software May 1985
- 9 Bawden, A. and Agre, P. What a parallel programming language has to let you say. AI Memo 796, M.1.T. Artificial Intelligence Laboratory Cambridge, Massachusetts September 1984
- 10 Courtemanche, A. MultiTrash, a Parallel Garbage Collector for MultiScheme M.I.T. B.S.E.E. Thesis Cambridge, Massachusetts January 1986
