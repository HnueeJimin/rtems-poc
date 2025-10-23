.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _metrics-and-status:

--------------------------------------
Metrics, Status, and Postponed Actions
--------------------------------------

For a conventional ISVV project, the ISVV Findings are reviewed and addressed mostly by the SW supplier (with some support from the ISVV contractor).
In this specific case, the SW supplier is mostly the RTEMS community.
By its nature, it is an open-source community, which the focus is not just the space industry, and has not been directly/contractually
involved in the RTEMS Qualification.

The European Space Agency (ESA), being a sponsor to provide an updated Real-Time Operating System (RTOS) to the space industry, and the one promoting the
`RTEMS SMP Qualification Data Packs (QDPs)`_ has been the one reviewing the raised Findings and helping to define the actions to address those.

Given this reality, an unusual work package was included for the ISVV Supplier to address the most relevant ISVV Findings.

The sub-sections below provide an overall status of the Findings raised, as well as their acceptance and implementation status.

Metrics on the Overall ISVV Analyses
====================================

The table below summarises all the ISVV Findings raised by ISVV activity, as well as their overall severity:

.. _findings-severity-table:

.. table:: Overall Findings' severity [1]_
    :class: longtable
    :widths: 13, 11, 11, 11, 11, 12, 12, 10, 9


    +-------------------+----------+------------------+------------+--------------+---------------------+--------------------+------------+-------------+
    |Severity \\ Status |QT Verif. |Test Suite Verif. |Req. Verif. |Design Verif. |Formal Methods Verif.|Source Code Analysis|Indep. Val. |Total        |
    +===================+==========+==================+============+==============+=====================+====================+============+=============+
    |Comment [2]_       |0 (0%)    |4 (21%)           |13 (30%)    |16 (39%)      |0 (0%)               |19 (23 %)           |0 (0%)      |**52 (25%)** |
    +-------------------+----------+------------------+------------+--------------+---------------------+--------------------+------------+-------------+
    |Minor [3]_         |13 (81%)  |14 (74%)          |22 (51%)    |22 (54%)      |3 (100%)             |25 (30%)            |1 (20%)     |**100 (48%)**|
    +-------------------+----------+------------------+------------+--------------+---------------------+--------------------+------------+-------------+
    |Major [4]_         |3 (19%)   |8 (5%)            |8 (19%)     |3 (7%)        |0 (0%)               |39 (47%)            |4 (80%)     |**58 (28%)** |
    +-------------------+----------+------------------+------------+--------------+---------------------+--------------------+------------+-------------+
    |**Total**          |**16**    |**19**            |**43**      |**41**        |**3**                |**83**              |**5**       |**210**      |
    +-------------------+----------+------------------+------------+--------------+---------------------+--------------------+------------+-------------+

During the ISVV activities all of these have been analysed and discussed with ESA.
As it can be seen within :numref:`findings-status-table`, around a quarter of those have been considered withdrawn or superseded.
This was due to the meanwhile provided clarifications and/or deeper analysis, and mostly due to the approach for source code analysis Findings, where
the focus was put on the ones having a direct functional impact.

Not to deviate from RTEMS main line of development, and not miss eventual sideways impacts, the approach for the confirmed/accepted ones has been:

   - Try to address the most relevant ones regarding documentation directly.

   - The ones regarding RTEMS SMP implementation were to be reported to the community and to be addressed on that scope.

As observed within :numref:`findings-status-table`, several of the ISVV Findings are still to be addressed in future RTEMS qualification scopes.
One also has to note that, even if Postponed [5]_ for this current scope, those have already been fully discussed with ESA and the actions to address these are
already fully defined within the Excel files where these are listed (namely within :ref:`[AD-20]<[AD-20]>` and :ref:`Annex B.3<annex_b3>`).

.. _findings-status-table:

.. table:: Overall Findings' acceptance and status :sup:`1`
    :class: longtable
    :widths: 15, 10, 11, 10, 11, 12, 12, 11, 8

    +-------------------+-------------+------------------+------------+--------------+---------------------+--------------------+------------+-------------+
    |Severity \\ Status |QT Verif.    |Test Suite Verif. |Req. Verif. |Design Verif. |Formal Methods Verif.|Source Code Analysis|Indep. Val. |Total        |
    +===================+=============+==================+============+==============+=====================+====================+============+=============+
    |Withdrawn [6]_     |0            |2                 |3           |8             |0                    |46                  |0           |59 (28%)     |
    +-------------------+-------------+------------------+------------+--------------+---------------------+--------------------+------------+-------------+
    |Superseded [7]_    |0            |2                 |0           |0             |0                    |0                   |0           |2 (1%)       |
    +-------------------+-------------+------------------+------------+--------------+---------------------+--------------------+------------+-------------+
    |Resolved [8]_      |3            |5                 |6           |1             |3                    |9                   |2           |29 (14%)     |
    +-------------------+-------------+------------------+------------+--------------+---------------------+--------------------+------------+-------------+
    |Postponed :sup:`5` |13           |10                |34          |32            |0                    |28                  |3           |120 (57%)    |
    +-------------------+-------------+------------------+------------+--------------+---------------------+--------------------+------------+-------------+
    |**Total**          |**16**       |**19**            |**43**      |**41**        |**3**                |**83**              |**5**       |**210**      |
    +-------------------+-------------+------------------+------------+--------------+---------------------+--------------------+------------+-------------+
    |Accepted [9]_      |16           |15                |40          |33            |3                    |37                  |5           |149          |
    |                   |             |                  |            |              |                     |                    |            |             |
    |                   |(**100%**)   |(**79%**)         |(**93%**)   |(**80%**)     |(**100%**)           |(**45%**)           |(**100%**)  |(**71%**)    |
    +-------------------+-------------+------------------+------------+--------------+---------------------+--------------------+------------+-------------+

Looking at this table from the bright side, one can confirm that the ISVV activities/analysis were effectively useful, as not only uncovered a considerable
number of Findings (210), but also the vast majority (71%) of those were confirmed as such/relevant.

.. [1] For a full list of ISVV Findings, its discussion details and resolution action, please refer to :ref:`[AD-20]<[AD-20]>` and :ref:`Annex B.3<annex_b3>`
   (this last one regarding code analysis).

.. [2] When classifying an ISVV Finding as "Comment", it means that the discrepancy found does not present any threat to the system.
   The RID was raised as a recommendation that aims at improving the quality of the affected item.

.. [3] When classifying an ISVV Finding as "Minor", it means that the discrepancy found is a minor issue.
   Although it does not present a major threat to the system, its correction should be done.

.. [4] When classifying an ISVV Finding as "Major", it means that the discrepancy found presents a major threat to the system.
   Its correction is pertinent.

.. [5] When the status of an ISVV Finding is "Postponed", it means that the resolution of the confirmed Finding has been postponed to a later stage.

.. [6] When the status of an ISVV Finding is "Withdrawn", it means that the Finding has been withdrawn as a consequence of the meanwhile provided clarifications.

.. [7] When the status of an ISVV Finding is "Superseded", it means that the Finding is somehow a duplication of a problem that has
   already been reported and is being addressed within another scope.

.. [8] When the status of an ISVV Finding is "Resolved", it means that the corrective action already took place.
   Note that in some cases the corrective action was to report to the community.

.. [9] The number of "Accepted" Findings, is the sum of the ones Resolved, plus the ones Postponed.


.. _findings-sts:

Findings Reported to the RTEMS Community
========================================

As already mentioned before, the ISVV Findings impacting RTEMS SMP implementation were reported to the RTEMS community.
The table below summarises their status as of 2023-06-20:

.. _tickets-table2:

.. table:: ISVV Findings reported to the RTEMS Community and their statuses
    :class: longtable
    :widths: 16, 19, 12, 43

    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |ISVV           |Status                    |Target      |RTEMS Community Ticket                                                        |
    |               |                          |            |                                                                              |
    |Finding [10]_  |                          |Milestone   |                                                                              |
    +===============+==========================+============+==============================================================================+
    |CODE-VER-004   |assigned defect           |7.1         |`#4805 - SPDX Licenses and Header File Formatting`_                           |
    |               |                          |            |                                                                              |
    |CODE-VER-005   |                          |            |                                                                              |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-006   |assigned defect           |7.1         |`#4806 - Header Source files format "extern C" missing`_                      |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-007   |assigned defect           |7.1         |`#4807 - Two consecutive paragraphs`_                                         |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-008   |assigned defect           |7.1         |`#4808 - Incorrect Formatting of "if", "while", or "for" Statements`_         |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-009   |assigned defect           |7.1         |`#4809 - Incorrect Formatting of "!" Statements`_                             |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-010   |assigned defect           |7.1         |`#4810 - Unfinished TODO section`_                                            |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-011   |assigned defect           |7.1         |`#4827 - Section left to be fixed in kern_tc.c and tls.h (FIXME)`_            |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-013   |assigned defect           |7.1         |`#4828 - Macro defined but magic number used instead`_                        |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-014   |new defect                |6.1         |`#4842 - Registers definitions wrongly defined when there are reserved bits`_ |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-018   |assigned defect           |Indefinite  |`#4852 - Deprecated Functions`_                                               |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-021   |assigned defect           |7.1         |`#4829 - Unclear comments`_                                                   |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-022   |assigned defect           |7.1         |`#4811 - Non-compliant Comments with Templates`_                              |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-023   |assigned defect           |7.1         |`#4812 - Discrepancy between Code and Comments`_                              |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-024   |assigned defect           |7.1         |`#4813 - Inaccurate comments at the beginning of file`_                       |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-025   |assigned defect           |7.1         |`#4814 - Incorrect Copyright License Information`_                            |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-026   |assigned defect           |7.1         |`#4815 - Function defined in header file`_                                    |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-028   |enhancement               |6.1         |`#4862 - Unused input parameters`_                                            |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-029   |*closed defect*           |6.1         |`#4855 - Input validity unchecked`_                                           |
    |               |                          |            |                                                                              |
    |               |*(wontfix)*               |            |                                                                              |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-030   |assigned defect           |7.1         |`#4816 - Wrong data type`_                                                    |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-032   |assigned defect           |7.1         |`#4830 - Output value not assigned`_                                          |
    |               |                          |            |                                                                              |
    |               |**closed defect (fixed)** |6.1         |`#4843 - Output value not assigned`_                                          |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-033   |*closed defect (invalid)* |7.1         |`#4817 - Wrong output type`_                                                  |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-036   |assigned enhancement      |6.1         |`#4844 - Unchecked boundaries`_                                               |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-041   |assigned defect           |6.1         |`#4850 - Variable not initialized in any file / missing #ifdefs`_             |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-043   |**closed defect (fixed)** |6.1         |`#4845 - Global variable declared/defined in the wrong file`_                 |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-044   |assigned defect           |Indefinite  |`#4846 - Code for test software`_                                             |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-052   |assigned defect           |7.1         |`#4831 - #pragmas to ignore warnings`_                                        |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-057   |**closed defect (fixed)** |6.1         |`#4822 - Function returning unchanged function input`_                        |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-058   |**closed defect (fixed)** |6.1         |`#4818 - Incomplete Statement`_                                               |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-062   |*closed defect*           |6.1         |`#4832 - CLANG flagged error`_                                                |
    |               |                          |            |                                                                              |
    |               |*(wontfix)*               |            |                                                                              |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-071   |assigned defect           |7.1         |`#4819 - Unclear #IF 1 Clause in File: Possible Error`_                       |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-073   |new enhancement           |6.1         |`#4875 - Power-down workaround`_                                              |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-074   |**closed defect (fixed)** |6.1         |`#4847 - Goto statements`_                                                    |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-076   |**closed defect (fixed)** |6.1         |`#4863 - Operations evaluation order`_                                        |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-078   |new defect                |7.1         |`#4864 - Bitwise operator applied to a signed operand`_                       |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |CODE-VER-079   |**closed defect (fixed)** |6.1         |`#4820 - Hazardous cast`_                                                     |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |VAL-001        |assigned enhancement      |Indefinite  |`#4849 - "Timer Server" is not directly usable`_                              |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |VAL-003        |new enhancement           |7.1         |`#4918 - Some functions are listed as unspecified on ICD`_                    |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+
    |VAL-005        |*closed defect*           |6.1         |`#4874 - Undefined behaviour`_                                                |
    |               |                          |            |                                                                              |
    |REQ-VER-008    |*(wontfix)*               |            |                                                                              |
    +---------------+--------------------------+------------+------------------------------------------------------------------------------+

One might refer to `RTEMS Releases`_ as to check the latest status and roadmap of RTEMS releases and the status of these issues in particular.

.. [10] Consider these Findings' IDs preceded by "RTEMS-SMP-".


.. _findings-by-isvv-team:

Findings Already Addressed
==========================

As mentioned earlier, within the ISVV project scope, a work package was included to address the most relevant ISVV Findings.
:numref:`addressed-findings-table` below, list the findings that have been already addressed :sup:`1` using the
`ISVV Findings Correction Branch`_ within the `ESA RTEMS SMP Qualification Repository`_.

.. tabularcolumns:: |>{\centering\arraybackslash}m{0.17\textwidth}
                    |>{\centering\arraybackslash}m{0.30\textwidth}
                    |m{0.45\textwidth}|

.. _addressed-findings-table:

.. table::  Findings already addressed [11]_
  :class: longtable

  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |ISVV Finding [10]_       |Finding Title            |Notes                                                                          |
  +=========================+=========================+===============================================================================+
  |REQ-VER-008              |Undefined behaviour      |Following the independent validation, requirements                             |
  |                         |                         |related with qualified items were updated as to                                |
  |                         |                         |better describe behaviour upon invalid                                         |
  |                         |                         |inputs/combinations.                                                           |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |REQ-VER-010              |No requirements          |Default text improved.                                                         |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |REQ-VER-022              |Performance limits       |Added units and filtered performance limits                                    |
  |                         |                         |according to board.                                                            |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |REQ-VER-024              |References to incorrect  |Updated section 5 of the SRS.                                                  |
  |                         |board                    |                                                                               |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |REQ-VER-041              |Units for data           |Added units for the values referring to size.                                  |
  |                         |representing a physical  |                                                                               |
  |                         |quantity                 |                                                                               |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |REQ-VER-043              |Indexed bookmarks        |Added indexed bookmarks to QDP documents.                                      |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |FM-001                   |Invalid Thread wait flags|Corrected sources.                                                             |
  |                         |used                     |                                                                               |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |FM-002                   |Run function prototype   |Corrected sources.                                                             |
  |                         |name not matching with   |                                                                               |
  |                         |call                     |                                                                               |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |FM-003                   |Unfinished work is       |Corrected sources.                                                             |
  |                         |deployed and causing     |                                                                               |
  |                         |compilation issues       |                                                                               |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |TS-VER-009               |Boundary tests for TS    |Updated sections 5.1 and 7.1 of the SUITP and                                  |
  |                         |validation               |section 5.1 of the SVS as to clarify the approach.                             |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |TS-VER-010               |Validation Plan contains |Addressed as part of the IVA test campaign.                                    |
  |                         |limited elaboration      |                                                                               |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |TS-VER-011               |Testing multiple task    |Addressed as part of the IVA test campaign.                                    |
  |                         |interactions             |                                                                               |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |TS-VER-013               |Incomplete SUITP strategy|Updated sections 5.1 and 7.1 of the SUITP and                                  |
  |                         |                         |section 5.1 of the SVS as to clarify the approach.                             |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |TS-VER-019               |Unit test objectives     |Updated sections 5.1 and 7.1 of the SUITP and                                  |
  |                         |reached through TS tests |section 5.1 of the SVS as to clarify the approach.                             |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |DESIGN-VER-010           |No architectural design  |SDD now contains an Architectural Design section                               |
  |                         |                         |rather than just the Detailed Design generated                                 |
  |                         |                         |from Doxygen.                                                                  |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |*CODE-VER-014*           |*Macros wrongly defined* |**Partially addressed**. *The generation (from RTEMS specifications) of        |
  |                         |                         |ftmctrl-regs.h, grgpio-regs.h, spwpnp-regs.h, and spwrmap-regs.h is fixed.*    |
  |                         |                         |Eventual issues in dsu4-regs.h and gr1553b-regs.h were, as of 2023-06-20,      |
  |                         |                         |still under discussion/clarification -- please refer to                        |
  |                         |                         |`#4842 - Registers definitions wrongly defined when there are reserved bits`_. |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |*CODE-VER-032*           |*Output value not        |**Partially addressed**. *For bsp_interrupt_\*                                 |
  |                         |assigned*                |functions, it has been clarified that the presence                             |
  |                         |                         |of error conditions is implementation-defined.*                                |
  |                         |                         |Still to be addressed for                                                      |
  |                         |                         |leon3_install_inter_processor_interrupt.                                       |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |CODE-VER-036             |Unchecked boundaries     |Added note within rtems_message_queue_send specification/ICD and added new     |
  |                         |                         |_Assert() in the code.                                                         |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |CODE-VER-041             |Variable not initialized |Implemented the proposed correction.                                           |
  |                         |in any file              |                                                                               |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |CODE-VER-043             |Global variable          |Moved the definition of this object to start.S and                             |
  |                         |declared/defined in the  |used a local symbol .Lbootcpuindex for it.                                     |
  |                         |wrong file               |Use a compare-and-swap instruction to assign the                               |
  |                         |                         |boot CPU. This allows a concurrent initialization.                             |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |CODE-VER-057             |Function returning       |Removed unused return values from functions'                                   |
  |                         |unchanged function input |signatures.                                                                    |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |CODE-VER-058             |Incomplete statement     |Not used a chained assignment for code clarity.                                |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |CODE-VER-074             |goto statements          |The goto label was directly after the loop, so it                              |
  |                         |                         |has been replaced with a break.                                                |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |CODE-VER-076             |"!", "&&" or "\|\|"      |Simplified _Objects_Is_api_valid.                                              |
  |                         |operand should have type |                                                                               |
  |                         |"bool"                   |                                                                               |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |CODE-VER-079             |Hazardous cast           |Added TM27_USE_VECTOR_HANDLER to select the                                    |
  |                         |                         |interrupt handler type used by the <tm27.h>                                    |
  |                         |                         |implementation, avoiding function pointer casts.                               |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |CODE-VER-083             |Requirement not fully    |Condition excluding nested usage removed from                                  |
  |                         |implemented              |requirement.                                                                   |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |VAL-002                  |Use of macros not in the |Removed directive-not-pre-qualified from these                                 |
  |                         |pre-qualified set        |interfaces/macros and improved requirements                                    |
  |                         |                         |specifications of these clock manager directives.                              |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+
  |VAL-004                  |Documentation refers to  |Following the independent validation,                                          |
  |                         |undefined behaviour on   |documentation has been updated as to                                           |
  |                         |cases where an error is  |better describe behaviour upon invalid                                         |
  |                         |to be expected           |inputs/combinations.                                                           |
  +-------------------------+-------------------------+-------------------------------------------------------------------------------+

Moreover, the following ones were also addressed, but rather within the `ESA RTEMS SMP Continuous Integration Repository`_
repository that is used to generate the QDPs, rather than in the QDP sources repositories.

  .. tabularcolumns:: |>{\centering\arraybackslash}m{0.17\textwidth}
                    |>{\centering\arraybackslash}m{0.30\textwidth}
                    |m{0.45\textwidth}|

.. _addressed-findings-table2:

.. table::  Findings addressed within the continuous integration repository
  :class: longtable

  +-------------------------+-------------------------+--------------------------------------------------+
  |ISVV Finding [10]_       |Finding Title            |Notes                                             |
  +=========================+=========================+==================================================+
  |QT-QTU-SIM-011           |docker solution –        |Branch "Non-coverity-functionality" has been      |
  |                         |daemon_ci.sh unnecessary |created in the repository in order to have a      |
  |                         |functions                |version which does not contain the Coverity       |
  |                         |                         |functionality. The master branch is still having  |
  |                         |                         |the functionality with Coverity. Coverity is part |
  |                         |                         |of the functionalities performed as validation in |
  |                         |                         |the QDP.                                          |
  +-------------------------+-------------------------+--------------------------------------------------+
  |QT-QTU-SIM-012           |docker solution –        |Some noisy comments have been removed from        |
  |                         |Makefile unnecessary     |Makefile.                                         |
  |                         |functions and comments   |                                                  |
  +-------------------------+-------------------------+--------------------------------------------------+
  |QT-QTU-SIM-013           |docker solution –        |The version of RTEMS was hardcoded. It has been   |
  |                         |Makefile contains        |modified for a var in the Makefile. In this case  |
  |                         |hardcoded version numbers|for VERSION_RTEMS=6.                              |
  +-------------------------+-------------------------+--------------------------------------------------+

.. [11] Refer also to the respective finding ID within `ISVV Findings Corrections Change Log`_ of the `ISVV Findings Correction Branch`_
   part of the `ESA RTEMS SMP Qualification Repository`_.

.. _`ISVV Findings Correction Branch`: https://gitrepos.estec.esa.int/external/rtems-smp-qualification-qual/-/tree/isvv-findings-corrections

.. _`ESA RTEMS SMP Qualification Repository`: https://gitrepos.estec.esa.int/external/rtems-smp-qualification-qual

.. _`ESA RTEMS SMP Continuous Integration Repository`: https://gitrepos.estec.esa.int/external/rtems-qual-continuous-integration-server

.. _`ISVV Findings Corrections Change Log`: https://gitrepos.estec.esa.int/external/rtems-smp-qualification-qual/-/commits/isvv-findings-corrections?ref_type=heads

.. _`RTEMS SMP Qualification Data Packs (QDPs)`: https://rtems-qual.io.esa.int

.. _`RTEMS Releases`: https://devel.rtems.org/wiki/Release

.. _`#4805 - SPDX Licenses and Header File Formatting`:                           https://devel.rtems.org/ticket/4805
.. _`#4806 - Header Source files format "extern C" missing`:                      https://devel.rtems.org/ticket/4806
.. _`#4807 - Two consecutive paragraphs`:                                         https://devel.rtems.org/ticket/4807
.. _`#4808 - Incorrect Formatting of "if", "while", or "for" Statements`:         https://devel.rtems.org/ticket/4808
.. _`#4809 - Incorrect Formatting of "!" Statements`:                             https://devel.rtems.org/ticket/4809
.. _`#4810 - Unfinished TODO section`:                                            https://devel.rtems.org/ticket/4810
.. _`#4827 - Section left to be fixed in kern_tc.c and tls.h (FIXME)`:            https://devel.rtems.org/ticket/4827
.. _`#4828 - Macro defined but magic number used instead`:                        https://devel.rtems.org/ticket/4828
.. _`#4842 - Registers definitions wrongly defined when there are reserved bits`: https://devel.rtems.org/ticket/4842
.. _`#4852 - Deprecated Functions`:                                               https://devel.rtems.org/ticket/4852
.. _`#4829 - Unclear comments`:                                                   https://devel.rtems.org/ticket/4829
.. _`#4811 - Non-compliant Comments with Templates`:                              https://devel.rtems.org/ticket/4811
.. _`#4812 - Discrepancy between Code and Comments`:                              https://devel.rtems.org/ticket/4812
.. _`#4813 - Inaccurate comments at the beginning of file`:                       https://devel.rtems.org/ticket/4813
.. _`#4814 - Incorrect Copyright License Information`:                            https://devel.rtems.org/ticket/4814
.. _`#4815 - Function defined in header file`:                                    https://devel.rtems.org/ticket/4815
.. _`#4862 - Unused input parameters`:                                            https://devel.rtems.org/ticket/4862
.. _`#4855 - Input validity unchecked`:                                           https://devel.rtems.org/ticket/4855
.. _`#4816 - Wrong data type`:                                                    https://devel.rtems.org/ticket/4816
.. _`#4830 - Output value not assigned`:                                          https://devel.rtems.org/ticket/4830
.. _`#4843 - Output value not assigned`:                                          https://devel.rtems.org/ticket/4843
.. _`#4817 - Wrong output type`:                                                  https://devel.rtems.org/ticket/4817
.. _`#4844 - Unchecked boundaries`:                                               https://devel.rtems.org/ticket/4844
.. _`#4850 - Variable not initialized in any file / missing #ifdefs`:             https://devel.rtems.org/ticket/4850
.. _`#4845 - Global variable declared/defined in the wrong file`:                 https://devel.rtems.org/ticket/4845
.. _`#4846 - Code for test software`:                                             https://devel.rtems.org/ticket/4846
.. _`#4831 - #pragmas to ignore warnings`:                                        https://devel.rtems.org/ticket/4831
.. _`#4822 - Function returning unchanged function input`:                        https://devel.rtems.org/ticket/4822
.. _`#4818 - Incomplete Statement`:                                               https://devel.rtems.org/ticket/4818
.. _`#4832 - CLANG flagged error`:                                                https://devel.rtems.org/ticket/4832
.. _`#4819 - Unclear #IF 1 Clause in File: Possible Error`:                       https://devel.rtems.org/ticket/4819
.. _`#4875 - Power-down workaround`:                                              https://devel.rtems.org/ticket/4875
.. _`#4847 - Goto statements`:                                                    https://devel.rtems.org/ticket/4847
.. _`#4863 - Operations evaluation order`:                                        https://devel.rtems.org/ticket/4863
.. _`#4864 - Bitwise operator applied to a signed operand`:                       https://devel.rtems.org/ticket/4864
.. _`#4820 - Hazardous cast`:                                                     https://devel.rtems.org/ticket/4820
.. _`#4849 - "Timer Server" is not directly usable`:                              https://devel.rtems.org/ticket/4849
.. _`#4918 - Some functions are listed as unspecified on ICD`:                    https://devel.rtems.org/ticket/4918
.. _`#4874 - Undefined behaviour`:                                                https://devel.rtems.org/ticket/4874

.. _postponed-findings:

Postponed Findings
==================

There were ISVV Findings that although confirmed as such, were not yet addressed.
The table below summarises the most relevant ones.

While using the upcoming RTEMS SMP Qualification Data Package (QDP) release 5, one shall be aware of these know issues,
and assess the risk they impose to the scope/mission/application on which the RTEMS SMP QDP is being used on.

.. tabularcolumns:: |>{\centering\arraybackslash}m{0.18\textwidth}
                    |m{0.29\textwidth}
                    |m{0.45\textwidth}|

.. _postponed-table:

.. table::  Most relevant postponed Findings
  :class: longtable

  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |ISVV Finding [10]_    |Finding Title                        |Further Details                                                              |
  +======================+=====================================+=============================================================================+
  |REQ-VER-004           |Incomplete requirements              |The requirements/specifications of "functional-type: action" have an         |
  |                      |                                     |incomplete text for these to really be understood as such and                |
  |                      |                                     |represent RTEMS implementation.                                              |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |REQ-VER-037           |Missing interfaces                   |One needs to check if interfaces within spec:/rtems/type/if/group            |
  |                      |                                     |needs to be updated not to mention interfaces not described in the           |
  |                      |                                     |ICD, or if the missing interfaces need to be added to ICD.                   |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |DESIGN-VER-004        |No SW User Manual (SUM) which        |Some typical SUM sections/information might be missing, which might          |
  |                      |follows ECSS clauses                 |be due to the generic nature of RTEMS. Further assessment is needed.         |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |DESIGN-VER-008        |Memory usage benchmarks              |Within section 4.8 of SW Configuration File (SCF)/SUM, one needs to          |
  |                      |                                     |add units for the values, and further contextualising information,           |
  |                      |                                     |otherwise one can't interpret the values.                                    |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |VAL-001               |"Timer Server" not directly usable   |For the current pre-qualified feature set of RTEMS, if one wants to          |
  |                      |                                     |use rtems_timer_initiate_server(), then it has to provide a custom           |
  |                      |                                     |stack allocator. This makes it inconvenient to use. One would need           |
  |                      |                                     |to provide a new directive to construct the timer server, e.g.,              |
  |                      |                                     |rtems_timer_server_construct().                                              |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |VAL-003               |Some functions are listed as         |One needs to improve the specification of some interfaces which are          |
  |                      |unspecified on ICD                   |currently set to unspecified interface-type.                                 |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |VAL-005               |Missing NULL pointer check for       |Although it might be considered as user responsibility, one could            |
  |                      |clock manager directives             |add logic that tests for NULL pointers within the clock manager              |
  |                      |                                     |directives, returning RTEMS_INVALID_ADDRESS where applicable.                |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |TS-VER-001            |No test cases descriptions           |Through out all the SVS, several test cases do not have a                    |
  |                      |                                     |description. A testcase description should be added for each test            |
  |                      |                                     |case.                                                                        |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |QT-QTU-SIM-008        |SPAMR - Fixed date and signature     |There is variable data on a signed document with fixed date.                 |
  |                      |for variable data                    |                                                                             |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |QT-QTU-SIM-015        |sphinxbuilder.py - bsp names         |If the BSP name contains underscores, then the document build                |
  |                      |with underscore                      |process will fail because the underscore, due to its special                 |
  |                      |                                     |meaning in latex. This is most noticeable on the document titles.            |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |QT-QTU-SIM-016        |ARM architecture's documents         |When building an ARM QDP, the ICD, SRS and SDD documents are                 |
  |                      |populated with SPARC specific        |populated with SPARC specific text. This is most noticeable                  |
  |                      |text                                 |on the document titles.                                                      |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-010          |TODO section left undone             |`#4810 - Unfinished TODO section`_                                           |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-011          |FIXME                                |`#4827 - Section left to be fixed in kern_tc.c and tls.h (FIXME)`_           |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-014 [12]_    |Macro wrongly defined                |`#4842 - Registers definitions wrongly defined when there are reserved bits`_|
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-018          |Deprecated Functions                 |`#4852 - Deprecated Functions`_                                              |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-023          |Code not in accordance with comments |`#4812 - Discrepancy between Code and Comments`_                             |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-026          |Function defined in header file      |`#4815 - Function defined in header file`_                                   |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-028          |Unused input parameter               |`#4862 - Unused input parameters`_                                           |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-029          |Input validity unchecked             |`#4855 - Input validity unchecked`_                                          |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-030          |Wrong data type                      |`#4816 - Wrong data type`_                                                   |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-032 :sup:`12`|Output value not assigned            |`#4830 - Output value not assigned`_                                         |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-044          |Code for test software               |`#4846 - Code for test software`_                                            |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-052          |#pragmas to ignore warnings          |`#4831 - #pragmas to ignore warnings`_                                       |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-071          |Confusing #IF 1 clause               |`#4819 - Unclear #IF 1 Clause in File: Possible Error`_                      |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-073          |Power-down workaround                |`#4875 - Power-down workaround`_                                             |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+
  |CODE-VER-078          |Bitwise operator applied to          |`#4864 - Bitwise operator applied to a signed operand`_                      |
  |                      |a signed operand                     |                                                                             |
  +----------------------+-------------------------------------+-----------------------------------------------------------------------------+

All of the Postponed ISVV Findings have already been fully discussed with ESA and the actions to address these are
already fully defined within the Excel files where these are listed (namely within :ref:`[AD-20]<[AD-20]>` and :ref:`Annex B.3<annex_b3>`).

.. [12] Findings RTEMS-SMP-CODE-VER-014 and RTEMS-SMP-CODE-VER-032 are partially addressed.
   Please refer to :numref:`addressed-findings-table` for details.