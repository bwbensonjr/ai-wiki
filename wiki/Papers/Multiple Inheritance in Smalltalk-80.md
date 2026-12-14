---
entities:
- '[[Meta/Entities/Paper]]'
title: Multiple Inheritance in Smalltalk-80
authors:
- Alan H. Borning
- Daniel H. H. Ingalls
year: 1982
zotero_item: zotero:8071846/YEZ7KH4H
source_url: https://aaaiprodmenu.wpengine.com/papers/00234-aaai82-056-multiple-inheritance-in-smalltalk-80/
---
# Multiple Inheritance in Smalltalk-80

By [[People/Alan H. Borning]], [[People/Daniel H. H. Ingalls]]. The paper lists [[Organizations/University of Washington]], [[Organizations/Xerox Palo Alto Research Center]] in its byline. Published in [[Conferences/AAAI 1982]], pp. 234-237.

Topics: [[Concepts/Multiple inheritance]], [[Concepts/Programming Languages]].

## Contribution

Borning and Ingalls describe how to let a Smalltalk class inherit from several superclasses. A local method can override inherited methods. If lookup finds distinct inherited implementations without a local override, the implementation reports a conflict. Inheriting the same implementation by several paths is permitted (pp. 234-235).

Their implementation constructs method dictionaries so the normal lookup path can be retained. Inherited methods are recompiled when field offsets change, and compiled methods can be reused when their offsets agree. The paper explains the treatment of names and overridden methods and compares the design with inheritance in ThingLab, PIE, Flavors, and LOOPS (pp. 235-237).

Source: [[Sources/Multiple Inheritance in Smalltalk-80]]. Page numbers refer to the printed proceedings.

## Supplied citation

Zotero item title: Multiple Inheritance in Smalltalk-80

Zotero author field: Daniel H. H. Ingalls Alan H. Borning

The proceedings header and paper byline supply the publication year, venue, author names and order.

## Linked references

- [[Papers/The Smalltalk-76 Programming System - Design and Implementation]].
- [[Papers/The Programming Language Aspects of ThingLab, A Constraint-Oriented Simulation Laboratory]].

## References

[Birtwistle 73]

Birtwistle, G.M., Dahl, O.-J., Myhrhaug, B., and Nygaard, K. SIMULA Begin. Auerbach Press, 1973.

[Bobrow and Stefik 82]

Bobrow, D.G., and Stefik, M.J.

LOOPS: An Object Oriented Programming

System for Interlisp.

1982.

[Borning 80]

Borning, A.H.

[Borning 81]

Multiple Inheritance in Smalltalk.

1980.

Unpublished report, Learning Research Group, Xerox PARC.

Borning, A.H.

[Cannon 80]

The Programming Language Aspects of ThingLab, A Constraint-Oriented Simulation

Laboratory.

ACM Transactions on Programming Languages and Systems 3(4):353-387, October, 1981.

Cannon, H.I.

[Curry 82]

[Goldberg 82]

Flavors.

Technical Report, MIT Artificial Intelligence Lab, 1980.

Curry, G., Baer, L., Lipkie, D., and Lee, B. Traits: An Approach to Multiple Inheritance Subclassing.

In ACM-SIGOA Conference on Office

Automation Systems. ACM, June, 1982.

Goldberg, A.J., Robson, D., and Ingalls, D.H.H. Smalltalk-80: The Language and its Implementation.

1982.

Forthcoming book.

[Goldstein and Bobrow 80]

Goldstein, I.P., and Bobrow, D.G.

Extending Object Oriented Programming in Smalitalk.

In Proceedings of the Lisp Conference. Stanford University, 1980.

Stanford University, 1980.

Ingalls, D.H.H.

The Smalitalk-76 Programming System: Design and Implementation.

In Proceedings of the Fifth Annual Principles of Programming Languages Symposium, pages 9-16. ACM, January, 1978.

The Xerox Learning Research Group. The Smalltalk-80 System. Byte 6(8):36-48, August, 1981.

[Ingalls 78]

[Ingalls 781

[LRG 81]

[LRG 811

Byte 6(8):36-48, August, 1981.

237
