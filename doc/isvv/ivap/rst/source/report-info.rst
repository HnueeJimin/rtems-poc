.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA
 
.. topic:: Identification, Copyrights and License

    | © 2022 Critical Software SA

    The copyright holders listed above grant that this document may be
    reproduced in whole or in part, or stored in a retrieval system, or
    transmitted in any form, or by any means electronic, mechanical,
    photocopying or otherwise, under the `Creative Commons
    Attribution-ShareAlike 4.0 International Public License
    <https://creativecommons.org/licenses/by-sa/4.0/legalcode>`_.

.. table::
    :class: longtable
    :widths: 20, 20, 20, 20, 20

    +--------------------------------------------------------------------------------------------------------+
    |Approval                                                                                                |
    +--------------------+--------------------+--------------------+--------------------+--------------------+
    |Version             |Name                |Function            |Signature           |Date                |
    +====================+====================+====================+====================+====================+
    |6                   |Bruno Antunes (CSW) |Project Manager     |                    |                    |
    |                    |                    |                    +                    +                    |
    +--------------------+--------------------+--------------------+--------------------+--------------------+


.. table::
    :class: longtable
    :widths: 40, 40, 20
    :align: center

    +----------------------------------------+----------------------------------------+--------------------+
    |Authors and Contributors                                                                              |
    +----------------------------------------+----------------------------------------+--------------------+
    |Name                                    |Description                             |Date                |
    +========================================+========================================+====================+
    |Pedro Tavares                           |Author                                  |2022-06-03          |
    +----------------------------------------+----------------------------------------+--------------------+
    |Xavier Ferreira                         |Contributor                             |2022-06-06          |
    +----------------------------------------+----------------------------------------+--------------------+


.. table::
    :widths: 20, 20, 40, 20

    +--------------------+--------------------+----------------------------------------+--------------------+
    |Revision History                                                                                       |
    +--------------------+--------------------+----------------------------------------+--------------------+
    |Version             |Date                |Description                             |Author              |
    +====================+====================+========================================+====================+
    | \-                 |2022-06-03          |Draft version for                       | Pedro Tavares      |
    |                    |                    |internal review.                        |                    |
    +--------------------+--------------------+----------------------------------------+--------------------+
    |1                   |2022-06-15          |Version submitted for the RTEMS SMP     | Xavier Ferreira    |
    |                    |                    |Independent Validation Test Readiness   |                    |
    |                    |                    |Review (TRR).                           |                    |
    +--------------------+--------------------+----------------------------------------+--------------------+
    |2                   |2022-10-21          |Version submitted for the RTEMS SMP     | Xavier Ferreira    |
    |                    |                    |Independent Validation Test Readiness   |                    |
    |                    |                    |Review (TRR) closeout.                  |                    |
    +--------------------+--------------------+----------------------------------------+--------------------+
    |3                   |2023-01-26          |Version submitted for the RTEMS SMP     | Xavier Ferreira    |
    |                    |                    |Independent Verification and Validation |                    |
    |                    |                    |Review (IVVR) 02.                       |                    |
    +--------------------+--------------------+----------------------------------------+--------------------+
    |4                   |2023-04-28          |Version submitted for the RTEMS SMP     | Xavier Ferreira    |
    |                    |                    |Final Review (FR) 01.                   |                    |
    +--------------------+--------------------+----------------------------------------+--------------------+
    |5                   |2023-06-20          |Version submitted for the RTEMS SMP     | Xavier Ferreira    |
    |                    |                    |Final Review (FR) 02.                   |                    |
    +--------------------+--------------------+----------------------------------------+--------------------+
    |6                   |2023-08-11          |Version submitted for the RTEMS SMP     | Xavier Ferreira    |
    |                    |                    |Final Review (FR) 03.                   |                    |
    +--------------------+--------------------+----------------------------------------+--------------------+


.. table::
    :class: longtable
    :widths: 20, 20, 40, 20

    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |Change Traceability                                                                                                    |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |Section                    |Section                      |Description & Comments                  |Reference           |
    +===========================+=============================+========================================+====================+
    |<ISSUE 1>                  |<ISSUE 2>                    | \-                                     | \-                 |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:ref:`Annex A<annex-A>`    |:ref:`Annex A<annex-A>`      |Re-worded sentence to clarify that      |TRR JF-4 RID.       |
    |                           |                             |excel file goes along this plan rather  |                    |
    |                           |                             |than attached within the pdf file       |                    |
    |                           |                             |itself.                                 |                    |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:numref:`val_env`          |:numref:`val_env`            |Re-worded to make clear that emulator   |TRR JF-3 RID.       |
    |                           |                             |already exists within the QDP (which    |                    |
    |                           |                             |is not dependent on remote access)      |                    |
    |                           |                             |and that remote access to ESA boards    |                    |
    |                           |                             |is for test binaries execution.         |                    |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:numref:`gen_comments`     |:numref:`gen_comments`       |Corrected reference to RTEMS version    |TRR CJ-01 RID.      |
    |                           |                             |from which RTMS SMP QDPs have been      |                    |
    |                           |                             |derived.                                |                    |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:numref:`table-wb-desc`    |:numref:`table-wb-desc`      |Included the "Mandelbrot set"           | \-                 |
    |                           |                             |calculation used in several test cases. |                    |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:numref:`table-tc-temp`    |:numref:`table-tc-temp`      |Added and renamed test case field and   |TRR MF-01 and MF-03 |
    |                           |                             |improved field description. This to be  |RIDs.               |
    |                           |                             |clear what has been the test case driver|                    |
    |                           |                             |, what are the related requirements and |                    |
    |                           |                             |which are the main sources of           |                    |
    |                           |                             |information.                            |                    |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:numref:`tc-summary`       |:numref:`tc-summary`         |Listed new test cases.                  |TRR MF-03 and JF-2  |
    |                           |                             |                                        |RIDs.               |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |<ISSUE 2>                  |<ISSUE 3>                    | \-                                     | \-                 |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:numref:`specs_templ`      |:numref:`specs_templ`        |Minor wording corrections while         | \-                 |
    |                           |                             |contextualising the Test Case           |                    |
    |                           |                             |Specification Template.                 |                    |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |<ISSUE 3>                  |<ISSUE 4>                    | \-                                     | \-                 |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:ref:`Annex A<annex-A>`    |:ref:`Annex A<annex-A>`      |Updated reference towards Test Case     | \-                 |
    |                           |                             |Specifications Worksheet.               |                    |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |<ISSUE 4>                  |<ISSUE 5>                    | \-                                     | \-                 |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:numref:`validation_plan`  |:numref:`validation_plan`    |Removed quote from SoW.                 | RID MF-07 of the FR|
    |                           |                             |                                        | Milestone.         |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:numref:`gen_comments`     |:numref:`gen_comments`       |Improved contextualising text.          | RID MF-02 of the FR|
    |                           |                             |                                        | Milestone.         |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:ref:`Annex A<annex-A>`    |:ref:`Annex A<annex-A>`      |Updated reference towards Test Case     | \-                 |
    |                           |                             |Specifications Worksheet.               |                    |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:numref:`risks_assumptions`|:numref:`risks_assumptions`  |Added a sentence, on the risks section, | RID MF-01 of the FR|
    |                           |                             |to clarify that, at the current stage,  | Milestone.         |
    |                           |                             |these have already been overcome/closed |                    |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |<ISSUE 5>                  |<ISSUE 6>                    | \-                                     | \-                 |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+
    |:numref:`gen_comments`     |:numref:`gen_comments`       |Improved contextualising text.          | RID MF-02 of the FR|
    |                           |                             |                                        | Milestone.         |
    +---------------------------+-----------------------------+----------------------------------------+--------------------+


.. table:: 
    :widths: 20, 20, 20, 20, 20

    +--------------------+--------------------+--------------------+--------------------+--------------------+
    |TBC/TBD                                                                                                 |
    +--------------------+--------------------+--------------------+--------------------+--------------------+
    |Page                |Section / Table /   |TBC/TBD             |Remarks             |Reference           |
    |                    |Figure              |                    |                    |                    |
    +====================+====================+====================+====================+====================+
    | \-                 | \-                 | \-                 | \-                 | \-                 |
    +--------------------+--------------------+--------------------+--------------------+--------------------+
