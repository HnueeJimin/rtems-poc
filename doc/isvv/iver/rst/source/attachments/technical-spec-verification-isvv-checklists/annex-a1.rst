.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. tabularcolumns:: |m{0.78\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}|

.. _ivetat1s3-table:

.. table:: Correctness & completeness checklist supporting IVE.TA.T1.S3
  :class: longtable

  +-------------------------------------------------------------------------------------------+------------------------------------+
  | .. _ivetat1s3:                                                                            |                                    |
  | 2 Correctness & Completeness (to support IVE.TA.T1.S3 [13]_ )                             |Verified                            |
  |                                                                                           |                                    |
  +===========================================================================================+====================================+
  |2.1 - Do the software requirements correctly represent the system requirements allocated to|:ref:`N/A<ivetat1s3>` :sup:`13`     |
  |software within the                                                                        |                                    |
  |assumptions and constraints identified for the system, taking into consideration any state |                                    |
  |transitions, data and control flows, and data usage and format?                            |                                    |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.2 - Do software requirements and modelled physical phenomena comply with applicable      |003, 017                            |
  |physical laws?                                                                             |                                    |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.3 - Do the precision specified for interfaces and calculations represent the requirements|:ref:`N/A<ivetat1s3>` :sup:`13`     |
  |of the system?                                                                             |                                    |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.4 - Is the specification of system events consistent with their intended interpretation? |:ref:`N/A<ivetat1s3>` :sup:`13`     |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.5 - Are the mode invariants for each system mode defined (i.e. under what conditions must|     Yes                            |
  |the system exit or remain in a given mode)?                                                |                                    |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.6 - Can the system's initial conditions fail to satisfy the initial mode's invariant?    |      Yes                           |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.7 - Is there a sequence of events that allows the system to enter a mode without         |     Yes                            |
  |satisfying the mode's invariant?                                                           |                                    |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.8 - Is there a sequence of events that allows the system to enter a mode, but never leave|     Yes                            |
  |(deadlock)?                                                                                |                                    |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.9 - Do the software requirements include specifications about start-up/restart handling  | .. _footnote2:                     |
  |such as system initialization, recovery after power off, reconfiguration activities etc?   | N/A [14]_                          |
  |                                                                                           |                                    |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.10 - Do the software requirements include specifications about entry in                  |010, 033, 036                       |
  |alarm/safe/failure mode?                                                                   |                                    |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.11 - For embedded software, do the software requirements include specifications about    |     Yes                            |
  |event/interruption handling/bus interface?                                                 |                                    |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.12 - For embedded software, do the software requirements define actions for memory       |     Yes                            |
  |(RAM/EEPROM) checks and error handling?                                                    |                                    |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.13 - For embedded software, do the software requirements define software patch/dump      | :ref:`N/A<footnote2>` :sup:`14`    |
  |procedures?                                                                                |                                    |
  +-------------------------------------------------------------------------------------------+------------------------------------+
  |2.14 - Are the software requirements externally and internally consistent (not implying    |002, 004, 011,                      |
  |formal proof consistency)? Are interactions between software requirements and assumptions  |014, 016, 017, 018                  |
  |embedded in them consistent? Do they represent system requirements? [15]_                  |019, 020, 022,                      |
  |                                                                                           |023, 024, 025,                      |
  |                                                                                           |026, 028, 032,                      |
  |                                                                                           |033, 037, 038                       |
  |                                                                                           |                                    |
  +-------------------------------------------------------------------------------------------+------------------------------------+


.. tabularcolumns:: |m{0.78\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}|

.. table:: Documentation checklist supporting IVE.TA.T1.S4
  :class: longtable

  +------------------------------------------------------------------------------------------+------------------------------------+
  |3 Documentation (to support IVE.TA.T1.S4)                                                 |Verified                            |
  +==========================================================================================+====================================+
  |3.1 - Are the software requirements documented in a consistent level of detail that       |                                    |
  |represent the system requirements?                                                        |                                    |
  |                                                                                          | :ref:`N/A<ivetat1s3>` :sup:`13`    |
  |                                                                                          |                                    |
  |                                                                                          |                                    |
  |                                                                                          |                                    |
  +------------------------------------------------------------------------------------------+------------------------------------+
  |3.2 - Are the Interface specifications documented in a consistent level of detail?        |029, 033, 036, 037,                 |
  |                                                                                          |038, 039, 040                       |
  +------------------------------------------------------------------------------------------+------------------------------------+
  |3.3 - Do software requirements interactions and assumptions correctly, consistently and   |003, 004, 005, 007,                 |
  |completely described?                                                                     |009, 010, 016, 017,                 |
  |                                                                                          |019, 020, 024, 029,                 |
  |                                                                                          |032                                 |
  |                                                                                          |                                    |
  |                                                                                          |                                    |
  |                                                                                          |                                    |
  |                                                                                          |                                    |
  +------------------------------------------------------------------------------------------+------------------------------------+




.. tabularcolumns:: |m{0.78\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}|

.. table:: Completeness checklist supporting IVE.TA.T1.S5
  :class: longtable

  +------------------------------------------------------------------------------------------+---------------------------------+
  |4 Completeness (to support IVE.TA.T1.S5)                                                  |Verified                         |
  +==========================================================================================+=================================+
  |4.1 - Do the software requirements completely implement the system architecture and system| :ref:`N/A<ivetat1s3>` :sup:`13` |
  |requirements they are                                                                     |                                 |
  |traced to in terms of functional and performance specifications, software product quality |                                 |
  |requirements, security                                                                    |                                 |
  |specifications, human factors engineering (ergonomics) specifications, data definition and|                                 |
  |database requirements?                                                                    |                                 |
  +------------------------------------------------------------------------------------------+---------------------------------+
  |4.2 - Do the software requirements include also the specification of the interfaces       |     Yes                         |
  |external to the software item?                                                            |                                 |
  +------------------------------------------------------------------------------------------+---------------------------------+
  |4.3 - Do software requirements include specifications for in flight modification (when    | :ref:`N/A<footnote2>` :sup:`13` |
  |applicable)?                                                                              |                                 |
  +------------------------------------------------------------------------------------------+---------------------------------+





.. tabularcolumns:: |m{0.78\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}|

.. table:: Structural verification checklist supporting IVE.TA.T1.S3
  :class: longtable

  +-------------------------------------------------------------------------------------------+-------------------------------+
  |5 Structural Verification (to support IVE.TA.T1.S3)                                        |Verified                       |
  +===========================================================================================+===============================+
  |5.1 - Is the information defined for each data appearing in the external interface section |  038                          |
  |consistent with its description in the overview, that should contain:                      |                               |
  |                                                                                           |                               |
  |- Name:                                                                                    |                               |
  |- Class: or function they belong to (e.g., input port, output port, application variable,  |                               |
  |  abbreviated term, function)                                                              |                               |
  |- Data type: (e.g., integer, time, Boolean, enumeration)                                   |                               |
  |- Acceptable values: Are there any constraints, ranges, limits for the values of this      |                               |
  |  data?                                                                                    |                               |
  |- Failure value: Does the data have a special failure value?                               |                               |
  |- Units or rates?                                                                          |                               |
  |                                                                                           |                               |
  +-------------------------------------------------------------------------------------------+-------------------------------+
  |                                                                                           | .. _footnote4:                |
  |5.2 - Are the Initial values of the data defined?                                          | No [16]_                      |
  |                                                                                           |                               |
  +-------------------------------------------------------------------------------------------+-------------------------------+
  |5.3 - If data represents a physical quantity, are its units properly specified?            |   022, 041                    |
  +-------------------------------------------------------------------------------------------+-------------------------------+
  |5.4 - If the data's value is computed, can that computation generate a non-acceptable      |042                            |
  |value?                                                                                     |                               |
  |                                                                                           |                               |
  +-------------------------------------------------------------------------------------------+-------------------------------+
  |5.5 - For each functional requirement that identify data references, do all data references|013, 038                       |
  |obey formatting conventions?                                                               |                               |
  |                                                                                           |                               |
  +-------------------------------------------------------------------------------------------+-------------------------------+
  |5.6 - Are all data referenced in the functional requirements listed in the input or output |  038                          |
  |sections?                                                                                  |                               |
  +-------------------------------------------------------------------------------------------+-------------------------------+
  |5.7 - Can any data use be inconsistent with the data's type, acceptable values, failure    |  019                          |
  |value, etc.?                                                                               |                               |
  +-------------------------------------------------------------------------------------------+-------------------------------+
  |5.8 - Can any data object definition be inconsistent with the data's type, acceptable      |  019, 033                     |
  |values, failure value, etc.?                                                               |                               |
  +-------------------------------------------------------------------------------------------+-------------------------------+
  |5.9 - Is each functional requirement identifying all input/output data?                    |  038                          |
  +-------------------------------------------------------------------------------------------+-------------------------------+
  |5.10 - Are all values written to each output data consistent with its intended function?   |  033                          |
  +-------------------------------------------------------------------------------------------+-------------------------------+
  |5.11 - Is there at least one function that uses each output data?                          | :ref:`No<footnote4>` :sup:`16`|
  +-------------------------------------------------------------------------------------------+-------------------------------+





.. tabularcolumns:: |m{0.78\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}|

.. table:: Testability checklist supporting IVE.TA.T1.S10
  :class: longtable

  +------------------------------------------------------------------------------------------+-----------------------+
  |6 Testability (to support IVE.TA.T1.S10)                                                  |Verified               |
  +==========================================================================================+=======================+
  |6.1 - Are the software requirements testable to objective validation criteria?            |004, 014, 015, 016,    |
  |                                                                                          |019                    |
  +------------------------------------------------------------------------------------------+-----------------------+
  |6.2 - Are the acceptance validation criteria for validating the software requirements     |004, 014, 015, 016,    |
  |objective and quantified?                                                                 |019                    |
  +------------------------------------------------------------------------------------------+-----------------------+
  |6.3 - Are the software requirements objective and unambiguous?                            |004, 005, 008, 014,    |
  |                                                                                          |015, 016, 019, 032, 033|
  +------------------------------------------------------------------------------------------+-----------------------+
  |6.4 - Are the software requirements simple?                                               |009, 029               |
  +------------------------------------------------------------------------------------------+-----------------------+





.. tabularcolumns:: |m{0.78\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}|

.. table:: Timing and sizing budgets checklist supporting IVE.TA.T1.S8
  :class: longtable

  +------------------------------------------------------------------------------------------+-------------------------------+
  |7 Timing and Sizing Budgets (to support IVE.TA.T1.S8)                                     |Verified                       |
  +==========================================================================================+===============================+
  |7.1 - Are the software requirements for timing and sizing budgets correct?                |022, 042                       |
  +------------------------------------------------------------------------------------------+-------------------------------+
  |7.2 - Are the software requirements for timing and sizing budgets with the accuracy       |:ref:`N/A<ivetat1s3>` :sup:`13`|
  |required by the upper level system performance applicable requirements?                   |                               |
  +------------------------------------------------------------------------------------------+-------------------------------+
  |7.3 - Are the criteria for validating sizing and timing budget requirements objective and |007, 022,                      |
  |quantitative?                                                                             |042                            |
  +------------------------------------------------------------------------------------------+-------------------------------+



.. tabularcolumns:: |m{0.78\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}|

.. table:: Clarity and readability checklist supporting IVE.TA.T1.S7
  :class: longtable

  +-------------------------------------------------------------------------------------------+----------------+
  |9 Clarity and Readability (to support IVE.TA.T1.S7)                                        |Verified        |
  +===========================================================================================+================+
  |9.1 - Is an overview of the system context provided?                                       |   Yes          |
  +-------------------------------------------------------------------------------------------+----------------+
  |9.2 - Are useless details avoided in requirements models and respective description?       |018, 022        |
  +-------------------------------------------------------------------------------------------+----------------+
  |9.3 - Is a model provided for each of the main requirements?                               |038             |
  +-------------------------------------------------------------------------------------------+----------------+
  |9.4 - Are all the requirements presented using the same layout and similar level of detail?|004, 010, 023,  |
  |                                                                                           |029, 038        |
  |                                                                                           |                |
  |                                                                                           |                |
  +-------------------------------------------------------------------------------------------+----------------+
  |9.5 - Does the software requirements documentation have a clear and consistent structure?  |018, 022, 024,  |
  |                                                                                           |039             |
  +-------------------------------------------------------------------------------------------+----------------+
  |9.6 - Is the documentation intelligible for the target readers and are all the required    |004, 007, 009,  |
  |elements for its understanding provided (i.e. acronyms, terms, conventions used, etc.)?    |014, 016,       |
  |                                                                                           |028, 029, 035,  |
  |                                                                                           |037             |
  +-------------------------------------------------------------------------------------------+----------------+



.. [13] This checklist, as originally presented within ISVV Guide :ref:`[RD-3]<[RD-3]>`, also supports IVE.TA.T1.S1.
   That sub-task is not in the current RTEMS SMP requirements verification scope.
   This because, Software System Specification is application/mission dependent and only considered upon RTEMS integration/reuse.

.. [14] N/A as related functionalities are not under RTEMS scope (at least directly).

.. [15] Last question not applicable due to footnote :sup:`13`.

.. [16] This is something to be checked by static analysis tools during code analysis,
   as it would be very difficult to achieve in a complete and systematic way at requirements side.
