---
entities:
- '[[Meta/Entities/Paper]]'
title: A Sufficient Condition for Backtrack-Free Search
authors:
- Eugene C. Freuder
year: 1982
zotero_item: zotero:8071846/BEMS5UDF
source_url: https://dl.acm.org/doi/10.1145/322290.322292
doi: 10.1145/322290.322292
---
# A Sufficient Condition for Backtrack-Free Search

By [[People/Eugene C. Freuder]]. The byline lists [[Organizations/University of New Hampshire]]. Published in [[Journals/Journal of the ACM]], vol. 29, no. 1, January 1982, pp. 24-32.

Topics: [[Concepts/Constraint satisfaction]], [[Concepts/Constraint propagation]], [[Concepts/Constraint graph width]].

## Contribution

**Sections 2-3, pp. 25-29.** Freuder connects the ordering of variables to the amount of local consistency needed to avoid backtracking. The width of an order is its largest number of earlier neighbors at any variable. If the strong consistency level exceeds that width, a consistent assignment to the earlier neighbors can always be extended to the next variable. The graph's width minimizes the order width over all orders. The paper also characterizes it by the largest minimum degree of a subgraph.

**Sections 4 and 6, pp. 29-32.** A parent-before-child order gives a tree width of one, so strong 2-consistency is sufficient for backtrack-free search. Other orders on the same tree can require more consistency. The conclusion notes that enforcing higher consistency can be expensive and can change the constraint graph, making the result useful for reasoning about representation and ordering without implying an efficient general solver.

Source: [[Sources/A Sufficient Condition for Backtrack-Free Search]].

## Supplied citation

Eugene C. Freuder (1982). A Sufficient Condition for Backtrack-Free Search. Journal of the ACM.

## Linked references

- [[Papers/Synthesizing Constraint Expressions]].
- [[Papers/Consistency in Networks of Relations]].
- [[Papers/Experimental Case Studies of Backtrack vs Waltz-Type vs New Algorithms for Satisficing Assignment Problems]].
- [[Papers/Understanding line drawings of scenes with shadows]].

## References

- 1 BERGE, C Graphs and Hypergraphs. North Holland, London, 1973.
- 2 BITNER, J.R., AND ReINGoLD, E M Backtrack programming techniques. Commun ACM 18, 11 (Nov. 1975), 651–656.
3. BoBRow, D G , AND RAPHAEL, B New programming languages for artificial ıntelligence research Comput Surv. 6, 3 (Sept. 1974), 153–174.
- 4 FrEUDER, E.C. Synthesizing constraint expressions. Commun. ACM 21, 11 (Nov 1978), 958–966
- 5 GAsCíniG, J Experımental case studies of backtrack vs Waltz-type vs new algorıthms for satisficıng assignment protlems. Proc. 2nd Nat Conf of the Canadian Society for Computational Studies of Intelligence, Toronto, Ontario, 1978, pp. 268-277
- 6 KNUTH, D E. Estimating the efficiency of backtrack programs Math. Comput 29 (Jan 1975), 121–136.
- 7 MACKwoRTH, A.K Consistency in networks of relations Artif. Intell. 8 (1977), 99–118
8. MATULA, D.W A min-max theorem for graphs with application to graph coloring S/AM Rev 10 (1968), 481–482
- 9 MATULA, D W, MARBLE, G , AND IsAACsON, J.D Graph colorıng algorthms In Graph Theory and Computng, R C Read, Ed , Academıc Press, New York, 1972, pp 109–122
- 10 NILssoN, N J. Problem-Solving Methods in Artficial Intelligence McGraw-Hill, New York, 1971
11. PuRDom, P W. Tree size by partial backtrackıng. SIAM J. Comput 7 (1978), 481–491.
- 12 SzEKEREs, G., AND WILF, H S. An inequalıty for the chromatic number of a graph J Comb Theory 4 (1968), 1–3.
- 13 TENENBAUM, JM, AND BARRow, H.G IGS A paradigm for integrating image segmentation and interpretation. In Pattern Recogntion and Artificial Intelligence, C.H. Chen, Ed , Academc Press, New York, 1976, pp 472–507
- 14 WALTz, D.L Understandıng line drawings of scenes with shadows. In The Psychology of Computer Vision, P H Winston, Ed , McGraw-Hıll, New York, 1975, pp 19–91.
- 15 WeLLs, M B. Elements of Combmatorial Computing Pergamon Press, New York, 1971.
16. WiRTH. N Algoruthms + Data Structures = Programs Prentice-Hall, Englewood Cliffs, N J , 1976
