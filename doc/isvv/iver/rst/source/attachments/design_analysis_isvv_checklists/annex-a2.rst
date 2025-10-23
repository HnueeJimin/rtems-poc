.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. tabularcolumns:: |m{0.83\textwidth}
                    |>{\centering\arraybackslash}m{0.11\textwidth}|

.. table:: Correctness and consistency checklist supporting IVE.DA.T1.S1
    :class: longtable

    +---------------------------------------------------------------------------------+--------------------+
    |2 Correctness & Consistency (to support IVE.DA.T1.S1 [17]_)                      |Verified            |
    +=================================================================================+====================+
    |2.1 - Are all software requirements traceable to all software components (in text|  011               |
    |or defined in models)?                                                           |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |2.2 - Are all software components (in text or defined in models) allocated to a  |  027, 035          |
    |software requirement?                                                            |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |2.3 - Does each component of the static architecture (packages, classes or       |  Yes               |
    |modules) and the dynamic architecture (software active objects such  as thread,  |                    |
    |tasks and processes) correctly implement the requirements it is traced to:       |                    |
    |i.e. not implementing more functionalities than the ones allocated?              |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |2.4 - Is each functionality of the software requirement implemented only once,   |  037               |
    |including when allocated to more than one software architectural design          |                    |
    |component?                                                                       |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |2.5 - Is the traceability to the upper level documents - namely the technical    |  .. _footnote6:    |
    |specification - provided and expressed in a uniform manner?                      |  N/A [18]_         |
    |                                                                                 |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |2.6 - Does the architecture promote separation between logic and data?           |  Yes               |
    +---------------------------------------------------------------------------------+--------------------+
    |2.7 - For real time software, are the computational models correct and           |  .. _footnote7:    |
    |consistent?                                                                      |  N/A [19]_         |
    |                                                                                 |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |2.8 - Has the architecture been adequately decomposed (i.e. complexity and       |  010               |
    |modularity) in accordance with quality requirements?                             |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |2.9 - Does the design implement proper sequence of events, inputs, outputs,      |  010               |
    |interfaces logic flow, allocation of timing and sizing budgets, and error        |                    |
    |handling?                                                                        |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |2.10 - Does the architecture properly implement the specifications about         |  038               |
    |start-up/restart handling such as system initialization, recovery after          |                    |
    |power off, reconfiguration activities etc?                                       |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |2.11 - Does the architecture properly implement the specifications about entry in|  039               |
    |alarm/safe/failure mode?                                                         |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |2.12 - For embedded software, does the architecture properly implement the       |  040               |
    |specifications about event/interruption handling?                                |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |2.13 - For embedded software, does the architecture implement the specified      |  Yes               |
    |actions for memory (RAM/EEPROM) checks and error handling?                       |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |2.14 - For embedded software, does the architecture implement the specified      |  041               |
    |software patch/dump procedures?                                                  |                    |
    +---------------------------------------------------------------------------------+--------------------+



.. tabularcolumns:: |m{0.83\textwidth}
                    |>{\centering\arraybackslash}m{0.11\textwidth}|

.. table:: Clarity and readability checklist supporting IVE.DA.T1.S7
  :class: longtable

  +---------------------------------------------------------------------------------+--------------------+
  |5 Clarity and Readability (to support IVE.DA.T1.S7)                              |Verified            |
  +=================================================================================+====================+
  |5.1 - Is an overview of the system context provided?                             |  010, 012          |
  +---------------------------------------------------------------------------------+--------------------+
  |5.2 - Are useless details avoided in architectural diagrams and respective       |  Yes               |
  |description?                                                                     |                    |
  +---------------------------------------------------------------------------------+--------------------+
  |5.3 - Is a model provided for each of the main architectural components?         |  010               |
  +---------------------------------------------------------------------------------+--------------------+
  |5.4 - Are all the components presented using the same layout and similar level of|  017, 018, 022     |
  |detail?                                                                          |                    |
  +---------------------------------------------------------------------------------+--------------------+
  |5.5 - Does the architectural design documentation have a clear and consistent    |  010               |
  |structure?                                                                       |                    |
  +---------------------------------------------------------------------------------+--------------------+
  |5.6 - Is the documentation intelligible for the target readers and are all the   |  012, 017, 018     |
  |required elements for its understanding provided (i.e. acronyms, terms           |                    |
  |conventions used, etc.)?                                                         |                    |
  +---------------------------------------------------------------------------------+--------------------+




.. tabularcolumns:: |m{0.83\textwidth}
                    |>{\centering\arraybackslash}m{0.11\textwidth}|

.. table:: Software user manual checklist supporting IVE.DA.T3.S5
    :class: longtable

    +---------------------------------------------------------------------------------+--------------------+
    |1 Software User Manual                                                           |Verified            |
    +=================================================================================+====================+
    |1.1 - Is the SUM containing the correct timing and sizing information?           |004, 008            |
    +---------------------------------------------------------------------------------+--------------------+
    |1.2 - Is the SUM containing correct and complete information on how the          |004                 |
    |software's contribution to system hazardous events is documented?                |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |1.3 - Is the SUM containing correct and complete information about features for  |004                 |
    |Fault Detection Isolation And Recovery (FDIR) in accordance with the technical   |                    |
    |specification (e.g. How does the software deal with the faults that  they are    |                    |
    |supposed to deal with)?                                                          |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |1.4 - Is the SUM containing correct and complete information about the handling  |004                 |
    |of hardware faults?                                                              |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |1.5 - Is the SUM explaining how the implemented software logic is not harming the|004                 |
    |hardware in any way?                                                             |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |1.6 - Does the user manual have a clear and consistent structure?                |001, 003, 004       |
    +---------------------------------------------------------------------------------+--------------------+
    |1.7 - Is the user manual intelligible for the target software users and are all  |001, 002, 003,      |
    |the required elements for its understanding provided (i.e. acronyms, terms,      |004, 005, 009       |
    |conventions used, etc.) ?                                                        |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |1.8 - Does the User Manual describe all the functionalities implemented by the   |004                 |
    |software? Is all the necessary information for performing the required           |                    |
    |operations provided?                                                             |                    |
    +---------------------------------------------------------------------------------+--------------------+
    |1.9 - Is the information provided in the User Manual consistent with the software|004, 007            |
    |implementation i.e. does the software behave as described?                       |                    |
    +---------------------------------------------------------------------------------+--------------------+


.. [17] This checklist, as originally presented within ISVV Guide [RD-3], also supports IVE.DA.T1.S4.
   That sub-task is not in the current RTEMS SMP verification scope.

.. [18] SRS chapter 8 that states that there are no upper level requirements.

.. [19] There are no computational models provided. The absence of models has been justified in section 9.4.7 of [RD-07].
