---
entities:
- '[[Meta/Entities/Paper]]'
title: Interchangeability Preprocessing Can Improve Forward Checking Search
authors:
- Brent W. Benson Jr.
- Eugene C. Freuder
year: 1992
zotero_item: zotero:8071846/S63W9WH6
---
# Interchangeability Preprocessing Can Improve Forward Checking Search

By [[People/Brent W. Benson Jr.]], [[People/Eugene C. Freuder]]. The byline lists [[Organizations/University of New Hampshire]]. Published in [[Conferences/ECAI 1992]], pp. 28-30.

Topics: [[Concepts/Constraint satisfaction]], [[Concepts/Value interchangeability]], [[Concepts/Forward checking]].

## Contribution

**Introduction.** Benson and Freuder ask when eliminating interchangeable values pays for itself before forward checking. Two values are neighborhood interchangeable if they have the same supporting values in each constraint involving their variable. This local test is sufficient for full interchangeability. Search can keep one representative and recover solutions involving other values by substitution.

**Experiments, Figures 1-5.** The authors compare plain forward checking with neighborhood-interchangeability preprocessing followed by forward checking. They count consistency checks to find all solutions or establish that none exist, including the setup cost. On the random binary problems studied, the combined approach tended to improve with larger variable counts and domains and with looser or sparser constraints. It could cost more for small problems or when preprocessing found few redundant values. The joint-parameter experiment suggests a region where the method helps. Performance on larger and nonrandom problems remained an open question.

Source: [[Sources/Interchangeability Preprocessing Can Improve Forward Checking Search]].

## Supplied citation

Brent W. Benson, Eugene C. Freuder (1992). Interchangeability preprocessing can improve forward checking search. Proceedings of the 10th European conference on Artificial intelligence. The printed byline gives the first author as Brent W. Benson Jr.

## Linked references

- [[Papers/Eliminating Interchangeable Values in Constraint Satisfaction Problems]].
- [[Papers/Increasing Tree Search Efficiency for Constraint Satisfaction Problems]].
- [[Papers/Consistency in Networks of Relations]].
- [[Papers/Constraint Satisfaction Algorithms]].
- [[Papers/Backtrack Programming]].

## References

- [1] Freuder, E. C. Eliminating interchangeable values in constraint satisfaction problems. Proc. AAAI-91. pp. 227-233. 1991.
- [3] Haralick, R. M., and Elliott, G. L. Increasing tree search efficiency. Artificial Intelligence, 14. pp. 263-313. 1980.
- [2] Golumb, S., and Baumert, L. Backtrack programming. JACM 12. pp. 516-524. 1965.
- [4] Mackworth, A. Constraint satisfaction. Encyclopedia of Artificial Intelligence. S. Shapiro, ed. vol. 1. John Wiley and Sons. New York. pp. 205-211. 1987.
- [6] Meseguer, P. Constraint satisfaction problems: an overview. AI Communications 2. pp. 3-17. 1989.
- [5] Mackworth, A. Consistency in networks of relations. Artificial Intelligence 8. pp. 99-118. 1977.
- [7] Nadel, B. Constraint satisfaction algorithms. Computational Intelligence. vol. 5, no. 4. pp. 188-224. 1989.
