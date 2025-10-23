.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _des-ver-section:


Architecture and Design Verification
====================================

As detailed within the SoW :ref:`[RD-4]<[RD-4]>`, the architecture and design analysis has been limited to the ISVV tasks and goals as defined
within :numref:`isvv-tasks-arch-design-table` below:


.. tabularcolumns:: |>{\centering\arraybackslash}m{0.16\textwidth}
                    |>{\centering\arraybackslash}m{0.16\textwidth}
                    |m{0.59\textwidth}|

.. _isvv-tasks-arch-design-table:

.. table:: ISVV tasks / goals for the RTEMS architecture and design verification
    :class: longtable

    +-------------------------+-------------------------+-------------------------+
    |Sub-scope                |ISVV Guide [RD-3] Ref.   |Main Goal                |
    +=========================+=========================+=========================+
    |Design Analysis          |IVE.DA.T1.S1             |Verify the SW            |
    |                         |                         |architectural design     |
    |                         |                         |external consistency with|
    |                         |                         |the TS.                  |
    |                         +-------------------------+-------------------------+
    |                         |IVE.DA.T1.S7             |Verify the readability of|
    |                         |                         |the architectural design.|
    |                         +-------------------------+-------------------------+
    |                         |IVE.DA.T3.S5             |Software User Manual     |
    |                         |                         |Verification.            |
    +-------------------------+-------------------------+-------------------------+


The first two activities (IVE.DA.T1.S1 and IVE.DA.T1.S7) of :numref:`isvv-tasks-arch-design-table` have been performed by Airbus, 
while the IVE.DA.T3.S5 activity was performed by Critical Software. For more detailed information on the Airbus analysis, please refer
to :ref:`[RD-8]<[RD-8]>` (some of the paragraphs below are already a snapshot/transcription of it).

Moreover, the Qualification Data Pack (QDP) releases inspected during this activity has been the QDP release 2 (IVE.DA.T1.S1 and IVE.DA.T1.S7)
and QDP release 3 (IVE.DA.T3.S5), as provided in ESA dedicated `RTEMS SMP QDP web site <https://rtems-qual.io.esa.int/>`_.
There one can also refer to this QDP's Software Configuration File (SCF) / Software User Manual (SUM) for further configuration details.

Regarding the IVE.DA.T1.S1 and IVE.DA.T1.S7 activities, two problems became apparent on the first examination of the documentation.

The first was a lack of a formal Tracing Matrix allowing the tracing of requirements to design
and vice versa. This gives an easy-to-use visual presentation of the traceability in a summary
format rather than checking off each requirement from a list and finding the part of the design
that it traces to. Although the PDF version of the SRS contains clickable hyperlinks these do
not work unless the user sets up their file structure to match the expected hyperlink paths
which are absolute rather than relative.

The second problem is a lack of a clearly defined Architectural Design. The Software Design,
as presented, contains no high-level diagrams to show the decomposition of the packages and
components, and to show the dependencies or interactions between them. The SDD sections are a
list of Modules in a simple hierarchy followed by a list of Classes in alphabetical order, a list
of Files, and finally documentation section for Modules, Classes and Files. The SDD
comprises some 4900 pages.

The IVE.DA.T1.S1 activity is intended to address all the software components of the architectural design.
However, given the identified problem that a proper architectural design is not present, and
only components at detailed design level are defined, it has been decided that the activity will
be executed on the detailed design instead of the architectural design. As a consequence, the
amount of review required to fully complete the task is increased by a large factor, and is no
longer compatible with the initial planning. For that reason, the activity was performed in a
time-bounded approach, as completeness could be achieved. It was assessed that at ~5000
pages the software design was too large to perform a 100% check so a subset was selected
based on the requirements that were checked for tracing. The lack of a Tracing Matrix made
this task more difficult since it would have presented the tracing between requirements and
design complements (in both directions) in table form allowing easy inspection.
This became even more complex because there is no separate architectural design. An
inspection of the model, based on the subset of requirements checked, and some random slice
reviewing was performed. There is no dynamic architecture presented or computational
model.

In IVE.DA.T1.S7 activity, the SDD PDF document and HTML model has been inspected to assess the readability in
accordance with the checklist provided by :ref:`[RD-3]<[RD-3]>`.


Regarding IVE.DA.T3.S5 activity, as mentioned within section 4.1.3 of Software Configuration File (SCF) of each Qualification Data Package (QDP),
the QDPs do not provide a SUM which strictly follows the ECSS clauses. Instead, the SCFs act themselves also as SUMs of the RTEMS QDPs.
Given this, the SCF of each default QDP, i.e., for GR712RC and GR740 boards in both Uni-core
and Symmetric Multiprocessing (SMP) configurations, has been analysed, namely :ref:`[AD-6]<[AD-6]>`, :ref:`[AD-7]<[AD-7]>`, :ref:`[AD-8]<[AD-8]>` and :ref:`[AD-9]<[AD-9]>`.

A summary of the ISVV findings reported within the scope of the architecture and design verification is provided in :numref:`isvv-findings-arch-design-table` below:


.. tabularcolumns:: |>{\centering\arraybackslash}m{0.17\textwidth}
                    |>{\centering\arraybackslash}m{0.21\textwidth}
                    |>{\centering\arraybackslash}m{0.17\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}|

.. _isvv-findings-arch-design-table:

.. table::  ISVV findings’ summary (regarding architecture and design)
  :class: longtable

  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |Finding Number                          |Finding Title       |Documents                               |Classification      |Problem Type        |
  +========================================+====================+========================================+====================+====================+
  |RTEMS-SMP-DESIGN-VER-001                |Document vs QDP     |:ref:`[AD-6]<[AD-6]>`,                  |Minor               |Readability and     |
  |                                        |releases            |:ref:`[AD-7]<[AD-7]>`,                  |                    |maintainability     |
  |                                        |                    |:ref:`[AD-8]<[AD-8]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-9]<[AD-9]>`                   |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-002                |RTEMS version from  |:ref:`[AD-2]<[AD-2]>`,                  |Minor               |Completeness        |
  |                                        |which QDPs have been|:ref:`[AD-3]<[AD-3]>`,                  |                    |                    |
  |                                        |derived             |:ref:`[AD-4]<[AD-4]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-5]<[AD-5]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-6]<[AD-6]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-7]<[AD-7]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-8]<[AD-8]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-9]<[AD-9]>`                   |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-003                |Unclear SUM         |:ref:`[AD-6]<[AD-6]>`,                  |Minor               |Readability and     |
  |                                        |                    |:ref:`[AD-7]<[AD-7]>`,                  |                    |maintainability     |
  |                                        |                    |:ref:`[AD-8]<[AD-8]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-9]<[AD-9]>`                   |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-004                |No SUM which follows|:ref:`[AD-6]<[AD-6]>`,                  |Major               |Correctness         |
  |                                        |ECSS clauses        |:ref:`[AD-7]<[AD-7]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-8]<[AD-8]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-9]<[AD-9]>`                   |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-005                |SCF missing acronyms|:ref:`[AD-6]<[AD-6]>`,                  |Comment             |Completeness        |
  |                                        |                    |:ref:`[AD-7]<[AD-7]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-8]<[AD-8]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-9]<[AD-9]>`                   |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-006                |SCF typos           |:ref:`[AD-6]<[AD-6]>`,                  |Comment             |Readability and     |
  |                                        |                    |:ref:`[AD-7]<[AD-7]>`,                  |                    |maintainability     |
  |                                        |                    |:ref:`[AD-8]<[AD-8]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-9]<[AD-9]>`                   |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-007                |SCF conflicting     |:ref:`[AD-6]<[AD-6]>`,                  |Minor               |Correctness         |
  |                                        |information         |:ref:`[AD-7]<[AD-7]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-8]<[AD-8]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-9]<[AD-9]>`                   |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-008                |Memory usage        |:ref:`[AD-6]<[AD-6]>`,                  |Major               |Completeness        |
  |                                        |benchmarks          |:ref:`[AD-7]<[AD-7]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-8]<[AD-8]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-9]<[AD-9]>`                   |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-009                |Commit hashes       |:ref:`[AD-6]<[AD-6]>`,                  |Minor               |Readability and     |
  |                                        |                    |:ref:`[AD-7]<[AD-7]>`,                  |                    |maintainability     |
  |                                        |                    |:ref:`[AD-8]<[AD-8]>`,                  |                    |                    |
  |                                        |                    |:ref:`[AD-9]<[AD-9]>`                   |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-010                |No architectural    |:ref:`[AD-14]<[AD-14]>`,                |Major               |Completeness        |
  |                                        |design              |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-011                |Requirements not    |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Completeness        |
  |                                        |traced to design    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-012                |No abbreviations/   |:ref:`[AD-14]<[AD-14]>`,                |Comment             |Readability and     |
  |                                        |acronym list        |:ref:`[AD-15]<[AD-15]>`,                |                    |maintainability     |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-013                |Unclear traced      |:ref:`[AD-14]<[AD-14]>`,                |Comment             |Readability and     |
  |                                        |requirements        |:ref:`[AD-15]<[AD-15]>`,                |                    |maintainability     |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-014                |No tracing matrix   |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Completeness        |
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-015                |No verification     |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Completeness        |
  |                                        |method              |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-016                |Incorrect source    |:ref:`[AD-14]<[AD-14]>`,                |Comment             |External consistency|
  |                                        |document            |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-017                |Missing descriptions|:ref:`[AD-14]<[AD-14]>`,                |Comment             |Completeness        |
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-018                |Brief descriptions  |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Correctness         |
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-019                |Incorrect macro     |:ref:`[AD-14]<[AD-14]>`,                |Comment             |External consistency|
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-020                |Untraced requirement|:ref:`[AD-14]<[AD-14]>`,                |Comment             |External consistency|
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-021                |Requirement wording |:ref:`[AD-14]<[AD-14]>`,                |Comment             |Correctness         |
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-022                |Incomplete/empty    |:ref:`[AD-14]<[AD-14]>`,                |Comment             |Completeness        |
  |                                        |design              |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-023                |Unexplained text    |:ref:`[AD-14]<[AD-14]>`,                |Comment             |Readability and     |
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |maintainability     |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-024                |Complex requirement |:ref:`[AD-14]<[AD-14]>`,                |Comment             |Readability and     |
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |maintainability     |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-025                |Untraced            |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Completeness        |
  |                                        |requirements        |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-026                |Incomplete          |:ref:`[AD-14]<[AD-14]>`,                |Minor               |External consistency|
  |                                        |requirements        |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-027                |Definition of       |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Correctness         |
  |                                        |modules             |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-028                |Design element names|:ref:`[AD-14]<[AD-14]>`,                |Minor               |Internal consistency|
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-029                |Empty section       |:ref:`[AD-14]<[AD-14]>`,                |Comment             |Internal consistency|
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-030                |Requirement naming  |:ref:`[AD-14]<[AD-14]>`,                |Comment             |External consistency|
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-031                |Incomplete          |:ref:`[AD-14]<[AD-14]>`,                |Comment             |Correctness         |
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-032                |Naming of design    |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Internal consistency|
  |                                        |elements            |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-033                |Unspecified elements|:ref:`[AD-14]<[AD-14]>`,                |Minor               |Readability and     |
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |maintainability     |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-034                |Language and        |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Completeness        |
  |                                        |compiler            |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |requirements        |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-035                |Untraced design     |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Completeness        |
  |                                        |components          |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-036                |Hyperlinks not      |:ref:`[AD-14]<[AD-14]>`,                |Comment             |External consistency|
  |                                        |working             |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-037                |Multiple traced     |:ref:`[AD-14]<[AD-14]>`,                |Minor               |External Consistency|
  |                                        |requirements        |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-038                |Missing specs       |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Completeness        |
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-039                |Safe mode missing   |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Completeness        |
  |                                        |                    |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-040                |Event Handling      |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Completeness        |
  |                                        |missing             |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+
  |RTEMS-SMP-DESIGN-VER-041                |Dump capability     |:ref:`[AD-14]<[AD-14]>`,                |Minor               |Completeness        |
  |                                        |missing             |:ref:`[AD-15]<[AD-15]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-16]<[AD-16]>`,                |                    |                    |
  |                                        |                    |:ref:`[AD-17]<[AD-17]>`                 |                    |                    |
  +----------------------------------------+--------------------+----------------------------------------+--------------------+--------------------+


As it can be seen in the following tables and charts, most of the findings were minor issues.
Regarding their type, completeness has been the most predominant issue type followed by readability and maintainability along with external consistency:


.. tabularcolumns |>{\centering\arraybackslash}m{0.3\textwidth}|m{0.3\textwidth}|m{0.3\textwidth}|

.. _findings-severity-arch-design-table:

.. table:: Findings’ severity (regarding architecture and design)
  :class: longtable

  +---------------------------------+---------------------------------+---------------------------------+
  |Severity                         |Count                            |Percentage                       |
  +=================================+=================================+=================================+
  |Comment                          |16                               |39,02%                           |
  +---------------------------------+---------------------------------+---------------------------------+
  |Minor                            |22                               |53,66%                           |
  +---------------------------------+---------------------------------+---------------------------------+
  |Major                            |3                                |7,32%                            |
  +---------------------------------+---------------------------------+---------------------------------+
  |**Total**                        |**41**                           |**100%**                         |
  +---------------------------------+---------------------------------+---------------------------------+




.. tabularcolumns |>{\centering\arraybackslash}m{0.22\textwidth}|m{0.22\textwidth}|m{0.22\textwidth}|m{0.22\textwidth}|

.. table:: Findings’ type (regarding architecture and design)
  :class: longtable

  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Type                     |ID                       |Count                    |Percentage               |
  +=========================+=========================+=========================+=========================+
  |External Consistency     |EC                       |7                        |17,07%                   |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Internal Consistency     |IC                       |3                        |7,32%                    |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Correctness              |CR                       |6                        |14,63%                   |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Technical Feasibility    |TF                       |0                        |0,00%                    |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Readability and          |R&M                      |9                        |21,95%                   |
  |Maintainability          |                         |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Completeness             |CP                       |16                       |39,02%                   |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |**Total**                |                         |**41**                   |**100%**                 |
  +-------------------------+-------------------------+-------------------------+-------------------------+



.. _rids-per-severity-arch-design-figure:

.. figure:: ../figures/arch-design-severity-distribution.png 
    :width: 70%
    :align: center
    
    Findings’ severity distribution (regarding architecture and design)



.. _rids-per-type-arch-design-figure:

.. figure:: ../figures/arch-design-type-distribution.png 
    :width: 70%
    :align: center
    
    Findings’ type distribution (regarding architecture and design)



For further details on each ISVV finding regarding architecture and design verification, please refer to :ref:`Annex B.2<annex_b2>`.


.. toctree::
   :maxdepth: 4
   :caption: Contents

   arch-design-recommendation