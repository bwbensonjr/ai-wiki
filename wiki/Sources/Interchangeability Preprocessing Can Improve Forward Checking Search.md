## Interchangeability Preprocessing Can Improve Forward Checking Search

Brent W. Benson Jr. Eugene C. Freuder* Department of Computer Science, University of New Hampshire

Durham, NH 03824, USA, bwb@cs.unh.edu, ecf@cs.unh.edu

Constraint satisfaction problems involve finding values for variables subject tò constraints on which combinations of values are permitted. They arise in a wide variety of domains, ranging from scene analysis to temporal reasoning. Interchangeability preprocessing removes redundant values from consideration prior to further search. The potential value of interchangeability preprocessing has been shown theoretically. In this paper we demonstrate its value experimentally, and provide insight into how its performance relates to problem structure.

## Abstract.

## Introduction

Solving a constraint satisfaction problem (CSP) involves finding a consistent set of values for the problem's variables given certain constraints on what combinations of values are allowed [4, 6]. In this work we are dealing with binary CSPs in which constraints indicate the allowed pairs of values between two variables.

interchangeable for a variable V iff every solution containing a as V's values is also a solution if we substitute b for a as V's value in that solution, and every solution containing b is also a solution if we substitute a for b as V's value in that solution. These values, a and b, are in some sense redundant and one of them can be removed, reducing the search space. Solutions containing the removed value can be obtained by simple substitution after the search is complete.

We say that two values, a and b, in a CSP are fully

Determining whether two values are fully interchangeable seems to require finding all solutions to the CSP, defeating its purpose as a method to reduce the search space before finding solutions. Instead, a much more tractable neighborhood interchangeability algorithm can be used to remove locally interchangeable values at a significantly lower cost. Two values, a and b, for a CSP variable V are neighborhood interchangeable iff for every constraint, C, on V. {i | (a, i) satisfies C} = {i | (b, i) satis fies C}. Neighborhood interchangeability preprocessing entails finding neighborhood interchangeable values and regorithm (n is the number of variables and d is the for finding neighborhood interchangeable values and

*This materialis based upon work supported by the National Science Foundation under Grant No. IRI-8913040.

moving them. In [1] Freuder presents an O(n²d²) almaximum number of values allowed for any variable) proves a theorem stating that neighborhood interchangeability is a sufficient, but not a necessary condition for full interchangeability. Using this as motivation, we begin to look for classes of CSPs where neighborhood interchangeability preprocessing reduces the total number of consistency checks needed to find all solutions to the problem.

## Experiments

In this section we compare two different algorithms, one with interchangeability preprocessing, the other without, on a variety of problems in order to judge the efectiveness of interchangeability preprocessing as a method for decreasing the number of consistency checks needed to find all the solutions to a particular constraint satisfaction problem. The first algorithm is forward checking and the second is interchangeability preprocessing followed by forward checking.

ited type of lookahead is used to remove inconsistent values further down the search tree. We are using this algorithm because it is one of the most highly regarded CSP algorithms in the literature [2, 3, 7]. In order to better understand how these two algorithms perform on a variety of problem types, we concentrated on four constraint problem parameters and tried to isolate them in terms of their effects on interchangeability. The individual characteristics that we chose to concentrate on were the number of variables, n, the maximum domain size for the variables, d, the tightness of the constraints, t, and the constraint density,

C.

©1992 B.W. BensonJr. and E.C. Fr ECAI 92. 10th European Conference on Artificial Intelligence Edited by B. Neumann Published in 1992 by John Wiley &amp; Sons, Ltd

Forward checking is search method in which a lim- In a aes    s es b aa set of possible values whose cardinality can vary from 1 to d, the maximum domain size. The value of t is a number between 0 and 1 that indicates the constraint tightness, or the fraction of the combinatorially aos   e t e at sde ant between two variables. A value of 0 implies that the two variables are unconstrained (the constraint is critically loose) and a value of 1 implies that there no is way to satisfy the constraint (it is very tight). The interesting cases are in between. Binary CSPs can be represented as graphs where the variables are nodes and the constraints are edges. Since we are only interested in connected constraint graphs, the minimum number of constraints in our graphs is n - 1. (Unconnected components correspond to subproblems that can be solved independently.) At most we can have (n² - n)/2 constraints. The constraint density is given by c which is a number between 0 and 1, indicating the fraction of additional constraints in a CSP between the minimum, n − 1, and the maximum, (n² − n)/2. Again, we concentrate on the intermediate values.

The tests were conducted in the following way. For each data point, 20 random problems were generated with the value of one of the parameters n, d, t, or c held constant while the values of the other parameters were randomiy chosen. The values of n and d were allowed to vary from 5 to 10. The values of t and c were allowed to vary from 0.1 to 0.9.

For each constraint problem, a forward checking search was run, keeping track of the number of consistency checks that were needed to find all solutions or show that no solution exists. The interchangeability preprocessing algorithm was then run removing any locally interchangeable values, and forward checking was run on the resulting problem. The cost of this algorithm combination was the number of consistency checks needed for both algorithms. Therefore, if no interchangeable values are found, the combined forward checking/interchangeability algorithm is always more costly. Once all of the problems were solved, the number of consistency checks was averaged over the number problems for each algorithm.

Before we ran the experiments our intuition was that problems with a large number of variables and a large number of domain values would have a better chance at having many interchangeable values. Also, it seemed plausible that the less tightly constrained each variable is, the more likely it is to have values that are interchangeable. This was borne out in the test data.

We now examine the collected data.

As we can see in figure 1, forward checking wins for small values of n, but forward checking with interchangeability preprocessing significantly outperforms straight forward checking for the largest value of n. The      t s to those for the number of variables. The hybrid algorithm wins for graphs with large d. For n = 10 and for d = 10 there were one or two hard problems on which forward checking performed especially badly, causing the average effort to jump significantly. Interchangeability preprocessing avoided such extremes and thus kept the overall average down well below that for forward checking without the preprocessing.

Figure 1: Number of Variables vs. Consistency Checks

<!-- image -->

Figure 2: Maximum Domain Size vs. Consistency Checks

<!-- image -->

Forward checking with interchangeability preprocessing loses to straight forward checking for tight cont s ss ce d e  soir ward checking as the constraints become looser (see figure 3). We see in figure 4 that forward checking with interchangeability preprocessing wins over straight forward checking for graphs that are sparsely connected (very small values of c) and then ends up losing to forward checking as the graphs become more connected.

In figure 5 each data point averages 20 runs with tightness and constraint density set to 0.3, and the number of variables and maximum domain sise varying between 7 and 9. Note that although the values of 0.3 and 9 are just below the crossover points in figures 1 through 4, none of these parameter values individually produced results favorable to interchangeability. However, taken together, they do appear to define a region of the parameter space for our random problems where interchangeability preprocessing reduces constraint checks. Moreover, the advantage grows as the size of the problem grows; while this data is clearly preliminary, the advantage appears to be growing at more than a linear rate.

Figure 3: Constraints Tightness vs. Consistency Checks

<!-- image -->

Figure 4: Constraint Density vs. Consistency Checks

<!-- image -->

Num of Vars = Max Domain Size Figure 5: Combining Factors

<!-- image -->

## Further Investigation

Having identified certain types of CSPs that lend thed ht o p nee processing, thre are more issues we hope to examine.

- How much better does the preprocessing perform on even larger values of n, d? Does it's performance continue to increase as problem size increases?
- Can we obtain a better mapping of interchangeability preprocessing's performance in the rest of our parameter space and use that to predict its
- How do ordering issues affect the relative performance of the combined algorithm in comparison to straight forward checking?
- How does the number of consistency checks correspond to the number of interchangeable values?
- Can interchangeability preprocessing be included in an arc consistency algorithm [5] to accomplish both types of preprocessing simultaneously with a cost savings?

## References

- [1] Freuder, E. C. Eliminating interchangeable values in constraint satisfaction problems. Proc. AAAI-91. pp. 227-233. 1991.
- [3] Haralick, R. M., and Elliott, G. L. Increasing tree search efficiency. Artificial Intelligence, 14. pp. 263-313. 1980.
- [2] Golumb, S., and Baumert, L. Backtrack programming. JACM 12. pp. 516-524. 1965.
- [4] Mackworth, A. Constraint satisfaction. Encyclopedia of Artificial Intelligence. S. Shapiro, ed. vol. 1. John Wiley and Sons. New York. pp. 205-211. 1987.
- [6] Meseguer, P. Constraint satisfaction problems: an overview. AI Communications 2. pp. 3-17. 1989.
- [5] Mackworth, A. Consistency in networks of relations. Artificial Intelligence 8. pp. 99-118. 1977.
- [7] Nadel, B. Constraint satisfaction algorithms. Computational Intelligence. vol. 5, no. 4. pp. 188-224. 1989.