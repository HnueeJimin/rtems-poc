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
    |4                   |Bruno Antunes       |Project Manager     |                    |                    |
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
    |Ricardo Torres                          |Author                                  |2022-11-11          |
    +----------------------------------------+----------------------------------------+--------------------+
    |Luis Alves                              |Contributor                             |2023-01-23          |
    +----------------------------------------+----------------------------------------+--------------------+
    |Xavier Ferreira                         |Contributor                             |2023-01-24          |
    +----------------------------------------+----------------------------------------+--------------------+


.. table::
    :widths: 20, 20, 40, 20

    +--------------------+--------------------+----------------------------------------+--------------------+
    |Revision History                                                                                       |
    +--------------------+--------------------+----------------------------------------+--------------------+
    |Version             |Date                |Description                             |Author              |
    +====================+====================+========================================+====================+
    | \-                 |2022-11-14          |Draft version for                       |Ricardo Torres      |
    |                    |                    |internal review.                        |                    |
    +--------------------+--------------------+----------------------------------------+--------------------+
    |1                   |2023-01-26          |Version submitted for Independent       |Xavier Ferreira     |
    |                    |                    |Verification and Validation Review 02.  |                    |
    +--------------------+--------------------+----------------------------------------+--------------------+
    |2                   |2023-04-28          |Version submitted for Final Review (FR) |Xavier Ferreira     |
    |                    |                    |01.                                     |                    |
    +--------------------+--------------------+----------------------------------------+--------------------+
    |3                   |2023-06-20          |Version submitted for Final Review (FR) |Xavier Ferreira     |
    |                    |                    |02.                                     |                    |
    +--------------------+--------------------+----------------------------------------+--------------------+
    |4                   |2023-08-11          |Version submitted for Final Review (FR) |Xavier Ferreira     |
    |                    |                    |03.                                     |                    |
    +--------------------+--------------------+----------------------------------------+--------------------+


.. table:: 
    :widths: 20, 20, 40, 20

    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |Change Traceability                                                                                                    |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |Section                     |Section                     |Description & Comments                  |Reference           |
    +============================+============================+========================================+====================+
    |<ISSUE 1>                   |<ISSUE 2>                   | \-                                     | \-                 |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    | \-                         |:numref:`val_config`        | Added section to describe the used     | IVVR-02 MF-02 RID. |
    |                            |                            | configuration.                         |                    |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |:numref:`test_results`      |:numref:`test_results`      | Updated reference towards Test Case    | \-                 |
    |                            |                            | specifications worksheet.              |                    |
    |:ref:`Annex A<annex-A>`     |:ref:`Annex A<annex-A>`     |                                        |                    |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |:ref:`Annex B<annex-B>`     |:ref:`Annex B<annex-B>`     | Updated reference towards Test         | \-                 |
    |                            |                            | Procedures.                            |                    |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |:numref:`observations`      |:numref:`observations`      | Improved clearness of some sentences.  | IVVR-02 MF-07 RID. |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |:numref:`res_summary`       |:numref:`res_summary`       | Added footnotes as to provide some     | IVVR-02 MF-08 RID. |
    |                            |                            | additional test case execution notes.  |                    |
    |                            |                            | Corrected execution status for test    |                    |
    |                            |                            | case #8 and #9.                        |                    |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |:numref:`table2`            |:numref:`table2`            | Added the Independent Validation Plan  | \-                 |
    |                            |                            | as an applicable document and corrected|                    |
    |Overall Document            |Overall Document            | some references to it.                 |                    |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |<ISSUE 2>                   |<ISSUE 3>                   | \-                                     | \-                 |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |:numref:`val_config`        |:numref:`val_config`        |Corrected a few typos.                  | RID JFS-13 of the  |
    |                            |                            |                                        | FR Milestone.      |
    |:numref:`observations`      |:numref:`observations`      |                                        |                    |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |:numref:`system_overview`   |:numref:`system_overview`   |Removed quote from SoW.                 | RID MF-07 of the FR|
    |                            |                            |                                        | Milestone.         |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |:numref:`gen_comments`      |:numref:`gen_comments`      |Improved the accuracy of some sentences.| RID MF-02 of the FR|
    |                            |                            |                                        | Milestone.         |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |:ref:`Annex A<annex-A>`     |:ref:`Annex A<annex-A>`     |Updated references towards test         | \-                 |
    |                            |                            |specifications.                         |                    |
    |:numref:`test_results`      |:numref:`test_results`      |                                        |                    |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |:numref:`ISVV_findings`     |:numref:`ISVV_findings`     |Added footnote regarding                | RID MF-05 of the FR|
    |                            |                            |RTEMS-SMP-VAL-02 and RTEMS-SMP-VAL-03.  | Milestone.         |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |<ISSUE 3>                   |<ISSUE 4>                   | \-                                     | \-                 |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |:numref:`gen_comments`      |:numref:`gen_comments`      |Improved contextualising                | MF-02 of the FR    |
    |                            |                            |text.                                   | Milestone.         |
    +----------------------------+----------------------------+----------------------------------------+--------------------+
    |:numref:`val_config`        |:numref:`val_config`        | Updated several sections to reflect    | RID MF-01 of the FR|
    |                            |                            | the status upon the last IVA campaign  | 02 Release.        |
    |:numref:`test_results`      |:numref:`test_results`      | using the content of QDP release 5.    |                    |
    |                            |                            |                                        |                    |
    |:numref:`ISVV_findings`     |:numref:`ISVV_findings`     |                                        |                    |
    |                            |                            |                                        |                    |
    |:numref:`observations`      |:numref:`observations`      |                                        |                    |
    |                            |                            |                                        |                    |
    |:numref:`annex-A`           |:numref:`annex-A`           |                                        |                    |
    |                            |                            |                                        |                    |
    |:numref:`annex-B`           |:numref:`annex-B`           |                                        |                    |
    +----------------------------+----------------------------+----------------------------------------+--------------------+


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
