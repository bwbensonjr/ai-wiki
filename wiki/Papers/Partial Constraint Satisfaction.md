---
entities:
- '[[Meta/Entities/Paper]]'
title: Partial Constraint Satisfaction
authors:
- Eugene C. Freuder
year: 1989
zotero_item: zotero:8071846/TBQ3Z3RD
source_url: https://ijcai.org/proceedings/1989/44
---
# Partial Constraint Satisfaction

By [[People/Eugene C. Freuder]]. The byline lists [[Organizations/University of New Hampshire]]. Published in [[Conferences/IJCAI 1989]], pp. 278-283.

Topics: [[Concepts/Constraint satisfaction]], [[Concepts/Partial constraint satisfaction]], [[Concepts/Branch and bound]].

## Contribution

**Sections 1-2, pp. 278-280.** Freuder asks what a solver should return if fully satisfying a constraint problem is impossible or impractical. The model specifies the original problem, a partially ordered space of possible problems, and a distance metric. A result pairs a modified problem with a solution to it. Necessary and sufficient distance bounds distinguish unacceptable changes from changes good enough to stop the search.

**Section 3 and Figures 1-2, pp. 280-283.** PCSP1 extends backtracking by adding permitted tuples when a tentative assignment would otherwise violate a constraint. It counts the tuples added as distance and uses branch and bound to discard branches too far from the original problem. Initial experiments on n-queens and an unsatisfiable variant show the tradeoff between search effort and the allowed distance. In some of the tested cases, accepting a partial solution reduced the number of checks.

Source: [[Sources/Partial Constraint Satisfaction]].

## Supplied citation

Eugene C. Freuder (1989). Partial Constraint Satisfaction.

## Linked references

- [[Papers/Constraint Hierarchies]].
- [[Papers/The Anatomy of Easy Problems - A Constraint-Satisfaction Formulation]].
- [[Papers/Increasing Tree Search Efficiency for Constraint Satisfaction Problems]].
- [[Papers/Consistency in Networks of Relations]].
- [[Papers/Experimental Case Studies of Backtrack vs Waltz-Type vs New Algorithms for Satisficing Assignment Problems]].

## References

- [Borning, et al., 1987] Borning, A, Duisberg, R., Freeman-Benson, B., Kramer, A., and Woolf, M., Constraint hierarchies, Proceedings ofOOPSLA '87, 1987.
- [Dechter and Pearl, 1985] Dechter, R. and Pearl J., The anatomy of easy problems: a constraint-satisfaction formulation, Proceedings of IJCAI-85, 1985.
- [Descotte and Latombe, 1985] Descotte, Y. and Latombe, J.C., Making compromises among antagonistic constraints in a planner, Artificial Intelligence 27, 183-217, 1985.
- [Fox, 1986] Fox, M., Observation on the role of constraints in problem solving, Proceedings Sixth Canadian Conference on Artificial Intelligence,1986.
- [Gaschnig, 1978] Gaschnig, J., Experimental case studies of backtrack vs. Waltz-type vs. new algorithms for satisficing assignment problems, Proceedings of the Second National Conference of the Canadian Society for Computational Studies of Intelligence, 1978.
- [Haralick and Elliott, 1980] Haralick R. and Elliott, G., Increasing tree search efficiency for constraint satisfaction problems, Artificial Intelligence 14, 263-313, 1980.
- [Haralick and Shapiro, 1979] Haralick, R. and Shapiro, L., The consistent labeling problem: part I, IEEE Trans. Pattern Anal. Machine Intell. 1, 173-184, 1979.
- [Lacroix and Lavency, 1987] Lacroix, M. and Lavency, P., Preferences: putting more knowledge into queries, Proceedings of the 15th International Conference on Very Large DataBases, 1987.
- [Mackworth, 1977] Mackworth, A., Consistency in networks of relations, Artificial Intelligence8, 99-118, 1977.
- [Mackworth and Freuder, 1985] Mackworth, A. and Freuder, E., The complexity of some polynomial network consistency algorithms for constraint satisfaction problems, Artificial Intelligence 25, 65-74, 1985.
- [Nadel, 1988] Nadel, B., Tree search and arc consistency in constraint satisfaction algorithms, in L. Kanal and V. Kumar (eds.) Search in Artificial Intelligence, New York: Springer-Verlag,1988.
- [Winston, 1984]Winston, P., Artificial Intelligence, second edition, Reading, MA: Addison-Wesley, 1984.
