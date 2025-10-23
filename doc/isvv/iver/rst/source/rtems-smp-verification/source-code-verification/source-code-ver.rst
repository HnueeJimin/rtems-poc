.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _src-code-verif-section:

Source Code Verification
========================

As detailed within the SoW :ref:`[RD-4]<[RD-4]>`, the source code analysis has been limited to the ISVV tasks and goals as defined
within :numref:`isvv-tasks-code-analysis-table` below:


.. tabularcolumns:: |>{\centering\arraybackslash}m{0.16\textwidth}
                    |>{\centering\arraybackslash}m{0.16\textwidth}
                    |m{0.59\textwidth}|

.. _isvv-tasks-code-analysis-table:

.. table:: ISVV tasks / goals for the RTEMS source code verification
    :class: longtable

    +-------------------------+-------------------------+-------------------------+
    |Sub-scope                |ISVV Guide [RD-3] Ref.   |Main Goal                |
    +=========================+=========================+=========================+
    |Source Code Analysis     |IVE.CA.T1.S5             |Verify source code       |
    |                         |                         |correctness with respect |
    |                         |                         |to technical             |
    |                         |                         |specification,           |
    |                         |                         |architectural design and |
    |                         |                         |detailed design.         |
    |                         +-------------------------+-------------------------+
    |                         |IVE.CA.T1.S6             |Verify the source code   |
    |                         |                         |readability,             |
    |                         |                         |maintainability and      |
    |                         |                         |conformance with the     |
    |                         |                         |applicable standards.    |
    |                         +-------------------------+-------------------------+
    |                         |IVE.CA.T1.S7             |Verify the dependability |
    |                         |                         |& safety of the source   |
    |                         |                         |code.                    |
    +-------------------------+-------------------------+-------------------------+

The sources at :code:`src\rtems-qual-only\bsps` and :code:`src\rtems-qual-only\cpukit` of the Qualification Data Package (QDP)
release 3, as provided in ESA dedicated `RTEMS SMP QDP web site <https://rtems-qual.io.esa.int/>`_, have been analysed in the scope of this activity
(QDP release 4 sources were also considered during ISVV Findings follow-up discussions with ESA, as in the meanwhile those were the latest ones).
In the web site, one can also refer to this QDP's Software Configuration File (SCF) / Software User Manual (SUM) for further configuration details.

The ISVV SW source code analysis activity objectives are the following, as presented in ISVV Plan :ref:`[AD-18]<[AD-18]>`:

   * External and internal consistency.
   * Adequacy and conformance to the software requirements and interfaces.
   * Correctness and Completeness.

Moreover, the the RTEMS SMP source code analysis was based in the methodology defined in section 4.3 of the ISVV Plan :ref:`[AD-18]<[AD-18]>`.

As starting point, all the files and functions have been listed and evaluated regarding mainly two metrics: the comment-code ratio and the cyclomatic complexity. 
In some cases, these metrics did not meet the target values as reported within ISVV findings RTEMS-SMP-CODE-VER-001 and RTEMS-SMP-CODE-VER-002
(for detailed metrics analysis data please refer to :ref:`Annex B.3<annex_b3>`).
Static analysis were also run using SonarQube and CppCheck. The outputted results analysed and integrated into the ISSV findings lists.
Those results also helped one to fill some of the code analysis checklist (refer to :ref:`Annex A.3<code-checklists>`) questions, although the majority of those
answered through manually inspection of the sources.

A summary of the ISVV findings reported within the scope of source code verification is provided in :numref:`isvv-summary-findings-code-table` below:


.. tabularcolumns:: |>{\centering\arraybackslash}m{0.29\textwidth}
                    |>{\centering\arraybackslash}m{0.29\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}|

                    
.. _isvv-summary-findings-code-table:

.. table:: ISVV findings' summary (regarding source code)
  :class: longtable

  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Finding Number           |Title                    |Classification           |Problem Type             |
  +=========================+=========================+=========================+=========================+
  |RTEMS-SMP-CODE-VER-001   |File below the 30% target|Major                    |Readability and          |
  |                         |for Comments Frequency   |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-002   |Target below 10 of       |Major                    |Readability and          |
  |                         |Cyclomatic Complexity not|                         |maintainability          |
  |                         |met                      |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-003   |Missing Includes         |Major                    |Completeness             |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-004   |No SPDX License          |Comment                  |External consistency     |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-005   |SPDX License misplaced   |Comment                  |External consistency     |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-006   |Header Files Format      |Comment                  |Internal consistency     |
  |                         |"extern C" missing       |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-007   |Two paragraphs           |Comment                  |Correctness              |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-008   |Format of "if", "while"  |Comment                  |Internal consistency     |
  |                         |or "for" statements are  |                         |                         |
  |                         |not properly defined     |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-009   |Format of "!" statements |Minor                    |Internal consistency     |
  |                         |might not be properly    |                         |                         |
  |                         |defined                  |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-010   |TODO section left undone |Major                    |Completeness             |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-011   |FIXME                    |Major                    |Completeness             |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-012   |Magic numbers/strings    |Minor                    |Readability and          |
  |                         |used instead of constants|                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-013   |Macro defined but magic  |Minor                    |Readability and          |
  |                         |number used instead      |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-014   |Macro wrongly defined    |Major                    |External consistency     |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-015   |Unknown Macro            |Comment                  |Completeness             |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-016   |Empty Function           |Minor                    |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-017   |Empty File               |Comment                  |Completeness             |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-018   |Deprecated Functions     |Major                    |Correctness              |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-019   |Commented code           |Comment                  |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-020   |Insufficient Comments    |Minor                    |Readability and          |
  |                         |although 30% target ratio|                         |maintainability          |
  |                         |is met                   |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-021   |Unclear comments         |Comment                  |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-022   |Comments not in          |Comment                  |External consistency     |
  |                         |accordance with template |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-023   |Code not in accordance   |Major                    |Correctness              |
  |                         |with comments            |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-024   |Inaccurate comments at   |Minor                    |Correctness              |
  |                         |the beginning of file    |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-025   |Incorrect Copyright      |Comment                  |External consistency     |
  |                         |License Information      |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-026   |Function defined in      |Major                    |External consistency     |
  |                         |header file              |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-027   |Function Declaration not |Major                    |Correctness              |
  |                         |found                    |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-028   |Unused input parameter   |Major                    |Internal consistency     |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-029   |Input validity unchecked |Major                    |Completeness             |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-030   |Wrong data type          |Major                    |Internal consistency     |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-031   |Cases not covered        |Minor                    |Completeness             |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-032   |Output value not assigned|Major                    |External consistency     |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-033   |Wrong output type        |Major                    |Internal consistency     |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-034   |Style Formatting         |Minor                    |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-035   |Unreachable code         |Major                    |Correctness              |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-036   |Unchecked boundaries     |Major                    |Completeness             |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-037   |Repeated code            |Minor                    |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-038   |Redundant assign         |Major                    |Internal consistency     |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-039   |Variable declared in a   |Minor                    |Readability and          |
  |                         |non-suitable place in the|                         |maintainability          |
  |                         |code                     |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-040   |Variable name unclear    |Minor                    |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-041   |Variable not initialized |Major                    |Internal consistency     |
  |                         |in any file              |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-042   |Variable type not        |Major                    |Readability and          |
  |                         |verifiable               |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-043   |Global variable          |Major                    |Readability and          |
  |                         |declared/defined  in the |                         |maintainability          |
  |                         |wrong file               |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-044   |Code for test software   |Major                    |Correctness              |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-045   |Function prototype       |Minor                    |Readability and          |
  |                         |declared in source file  |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-046   |Division not tested for  |Major                    |Correctness              |
  |                         |zero                     |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-047   |Variable declaration     |Minor                    |Correctness              |
  |                         |placed inside loop       |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-048   |Elements outside of the  |Major                    |Completeness             |
  |                         |qualification scope      |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-049   |Recursive calls of       |Major                    |Correctness              |
  |                         |functions                |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-050   |Unchecked conversion     |Major                    |Internal consistency     |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-051   |Never ending cycles      |Minor                    |Correctness              |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-052   |#pragmas to ignore       |Major                    |Correctness              |
  |                         |warnings                 |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-053   |Function is never used   |Minor                    |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-054   |Obsolete function called |Major                    |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-055   |Variable scope is too    |Minor                    |Readability and          |
  |                         |large                    |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-056   |Single variable struct   |Comment                  |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-057   |Function returning       |Major                    |Readability and          |
  |                         |unchanged function input |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-058   |Incomplete statement     |Major                    |Technical feasibility    |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-059   |Dummy do-while           |Minor                    |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-060   |Typos/small mistakes     |Comment                  |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-061   |Unused functionality     |Minor                    |Internal consistency     |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-062   |CLANG flagged error      |Minor                    |Completeness             |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-063   |Missing design details   |Comment                  |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-064   |Possible floating point  |Minor                    |Correctness              |
  |                         |number equality          |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-065   |BITSET definitions       |Minor                    |Internal consistency     |
  |                         |missing                  |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-066   |Functions with           |Comment                  |Internal consistency     |
  |                         |overlapping goals        |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-067   |Unnecessary IF condition |Minor                    |Internal consistency     |
  |                         |in function              |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-068   |Variable could be defined|Comment                  |Correctness              |
  |                         |as a constant            |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-069   |Unread Variable          |Comment                  |Correctness              |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-070   |Inconsistent returns     |Comment                  |Internal consistency     |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-071   |Confusing #IF 1 clause   |Major                    |Correctness              |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-072   |No guaranty that         |Comment                  |Technical feasibility    |
  |                         |interrupts are on        |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-073   |Low power workaround     |Major                    |Technical feasibility    |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-074   |goto statements          |Major                    |Readability and          |
  |                         |                         |                         |maintainability          |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-075   |Different code           |Major                    |Correctness              |
  |                         |compiled/generated just  |                         |                         |
  |                         |for static analysis      |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-076   |"!", "&&" or "||" operand|Major                    |Correctness              |
  |                         |should have type "bool". |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-077   |Missing explicit cast    |Major                    |Correctness              |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-078   |Bitwise operator applied |Major                    |Correctness              |
  |                         |to a signed operand      |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-079   |Hazardous cast           |Major                    |Correctness              |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-080   |Use of "strlen"          |Minor                    |Correctness              |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-081   |Lack of Assembly         |Minor                    |Completeness             |
  |                         |standards                |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-082   |No default of case       |Minor                    |Completeness             |
  |                         |statement                |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |RTEMS-SMP-CODE-VER-083   |Requirement not fully    |Major                    |Completeness             |
  |                         |implemented              |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+


As it can be seen in the following tables and charts, most of the findings were major issues.
Regarding their type, readability and maintainability has been the most predominant issue type followed by correctness and internal consistency:


.. tabularcolumns |>{\centering\arraybackslash}m{0.3\textwidth}|m{0.3\textwidth}|m{0.3\textwidth}|

.. _findings-severity-code-table:

.. table:: Findings’ severity (regarding source code)
  :class: longtable

  +---------------------------------+---------------------------------+---------------------------------+
  |Severity                         |Count                            |Percentage                       |
  +=================================+=================================+=================================+
  |Comment                          |19                               |22,89%                           |
  +---------------------------------+---------------------------------+---------------------------------+
  |Minor                            |25                               |30,12%                           |
  +---------------------------------+---------------------------------+---------------------------------+
  |Major                            |39                               |46,99%                           |
  +---------------------------------+---------------------------------+---------------------------------+
  |**Total**                        |**83**                           |**100%**                         |
  +---------------------------------+---------------------------------+---------------------------------+




.. tabularcolumns |>{\centering\arraybackslash}m{0.22\textwidth}|m{0.22\textwidth}|m{0.22\textwidth}|m{0.22\textwidth}|

.. _findings-type-code-table:

.. table:: Findings’ type (regarding source code)
  :class: longtable

  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Type                     |ID                       |Count                    |Percentage               |
  +=========================+=========================+=========================+=========================+
  |External Consistency     |EC                       |7                        |8,43%                    |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Internal Consistency     |IC                       |14                       |16,87%                   |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Correctness              |CR                       |22                       |26,51%                   |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Technical Feasibility    |TF                       |3                        |3,61%                    |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Readability and          |R&M                      |24                       |28,92%                   |
  |Maintainability          |                         |                         |                         |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |Completeness             |CP                       |13                       |15,66%                   |
  +-------------------------+-------------------------+-------------------------+-------------------------+
  |**Total**                |                         |**83**                   |**100%**                 |
  +-------------------------+-------------------------+-------------------------+-------------------------+



.. _rids-per-severity-code-figure:

.. figure:: ../figures/code-severity-distribution.png 
    :width: 70%
    :align: center
    
    Findings’ severity distribution (regarding source code)



.. _rids-per-type-code-figure:

.. figure:: ../figures/code-type-distribution.png 
    :width: 70%
    :align: center
    
    Findings’ type distribution (regarding source code)



For further details on each ISVV finding regarding source code verification, please refer to :ref:`Annex B.3<annex_b3>`.


.. toctree::
   :maxdepth: 4
   :caption: Contents

   code-ver-recommendation