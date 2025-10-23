.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _formal-methods-section:

Formal Methods Verification
===========================

As detailed within the SoW :ref:`[RD-4]<[RD-4]>`, the formal methods activity has been limited to the ISVV tasks and goals as defined
within :numref:`isvv-tasks-fm-table` below:


.. tabularcolumns:: |>{\centering\arraybackslash}m{0.16\textwidth}
                    |>{\centering\arraybackslash}m{0.16\textwidth}
                    |m{0.59\textwidth}|

.. _isvv-tasks-fm-table:

.. table:: ISVV tasks / goals for the RTEMS ISVV formal methods activity
    :class: longtable

    +-------------------------+-------------------------+-------------------------+
    |Sub-scope                |ISVV Guide [RD-3] Ref.   |Main Goal                |
    +=========================+=========================+=========================+
    |Formal Methods           |N/A                      |Continue the work        |
    |                         |                         |performed by the QDP     |
    |                         |                         |project team by analysing|
    |                         |                         |the formal methods       |
    |                         |                         |deliverables produced    |
    |                         |                         |(i.e., FV1-200-VS,       |
    |                         |                         |FV2-201-VS and           |
    |                         |                         |FV3-202-VS).             |
    |                         +-------------------------+-------------------------+
    |                         |N/A                      |From FV3-202-VS, perform |
    |                         |                         |the identified           |
    |                         |                         |improvement(s),          |
    |                         |                         |considering its relevance|
    |                         |                         |and the effort involved, |
    |                         |                         |with ESA's agreement.    |
    |                         +-------------------------+-------------------------+
    |                         |N/A                      |Minor updates to         |
    |                         |                         |FV1-200-VS, FV2-201-VS   |
    |                         |                         |and FV3-202-VS and       |
    |                         |                         |associated QDP artifacts.|
    |                         +-------------------------+-------------------------+
    |                         |N/A                      |Publication of the formal|
    |                         |                         |verification findings in |
    |                         |                         |the RTEMS community.     |
    +-------------------------+-------------------------+-------------------------+
	
The correctness of the RTEMS SMP can be assured with the help of Formal Verification techniques, by proving correct the mathematical model that specifies the properties expected for the software.

The Formal Methods activity performed in the previous RTEMS SMP qualification phase consisted of software modulation with Promela language and further tests generation with the SPIN model checker.
SPIN tool, along with C templates and header files, is capable of generating test cases by checking the negation of code properties modelled with Promela.
See :ref:`[AD-19]<[AD-19]>` for a full overview of the RTEMS code modulation and test generation process with Promela and SPIN, respectively.
With the help of python tools, the  generated code for the tests is automatically deployed and built in the test-suite for multiple SPARC architectures such as Leon3/GR712RC or Leon4/GR740.

In the scope of the initial RTEMS SMP qualification, the verification of three algorithms/managers had already started, namely for:

   * Case Study 1: The Chains API
   * Case Study 2: The Event Manager
   * Case Study 3: MrsP Thread Queues

.. note::
  
  The Qualification Data Pack (QDP) release inspected during this activity has been the QDP release 3, as provided in ESA dedicated 
  `RTEMS SMP QDP web site <https://rtems-qual.io.esa.int/>`_. There one can also refer to this QDP's Software Configuration File
  (SCF) / Software User Manual (SUM) for further configuration details.

During the scope of the current RTEMS SMP ISVV verification activities, one has first tried to execute these 3 Case Studies.
Critical Software had to improve the C code to solve the compilation issues when building the generated tests with the new RTEMS SMP version.
All the tests were successfully built using waf and run using sparc-rtems6-sis.

Then one noticed that Dr. Andrew Butterfield and his students, from Trinity College Dublin (which were part of the previous RTEMS SMP qualification consortium), had continued to perform Formal Methods verification of the RTEMS SMP.

Several meetings took place to better access the latest developments in the initial 3 case studies (based on the analysis and improvements of the previous formal methods documentation, :ref:`[AD-19]<[AD-19]>`, :ref:`[RD-9]<[RD-9]>` and :ref:`[RD-10]<[RD-10]>`, already included in the QDP) and new other case studies, namely:

   * Case Study 4: Barrier Manager
   * Case Study 5: Message Manager

In addition, artifacts from previous formal methods verification were compared with the current ones generated by the ISVV team.
Critical Software was in constant cooperation with Dr. Andrew Butterfield.

The full integration of Formal Methods was not yet completed, as the RTEMS community wants to integrate it into a specific structure, which is still under discussion.
A patch, https://lists.rtems.org/pipermail/devel/2022-July/072167.html, has been already submitted by Dr. Andrew Butterfield and his team to the RTEMS community in relation
to its engineering guide to allow future integration of Formal Methods work.

The following sections present a brief description of each case study and the related findings/updates.
For a detailed description of all the process, from modelling to test generation, refer to :ref:`[AD-19]<[AD-19]>`.

Case Study 1: The Chains API
----------------------------

This first case study consisted in the study of how to automatically generate tests from Promela models using SPIN.
For the first approach the focus was on two API calls, Chain Append and Chain Get.
All the 21 generated test scenarios from The Chains API study case were successful in the current version of RTEMS SMP.

No findings were reported within the scope of case study 1.

Case Study 2: The Event Manager
-------------------------------

The Event Manager works as a central manager for task communication and synchronisation.
It is used for semaphores implementations and scheduling processes.
Case study 2 is more complex than case study 1, as it involves task concurrency and communication.
Nevertheless, it has a small number of API calls, Event Send and Event Receive.

The single Finding (classified as Minor) reported within the scope Formal Methods activity for case study 2 is listed in the table below:


.. tabularcolumns:: |>{\centering\arraybackslash}m{0.17\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}
                    |m{0.60\textwidth}|

.. _fm-case-2-table:

.. table::  Formal methods case study 2 findings’
  :class: longtable

  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |Finding Number                   |Title                            |Recommendation                                                                                     |
  +=================================+=================================+===================================================================================================+
  |RTEMS-SMP-FM-001                 |Invalid Thread wait flags used   |THREAD_WAIT_FLAGS_INITIAL is not defined in the new version of RTEMS SMP. The use of               |
  |                                 |                                 |THREAD_WAIT_FLAGS_INITIAL is to be replaced by THREAD_WAIT_STATE_READY in event-mgr-model-run.h.   |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+

Case Study 3: The MrsP Thread Queues
------------------------------------

Case study 3 dealt with the highly complex implementation of MrsP Protocol which is focused on thread queues implementations.
An end-to-end scenario, consisting of multiple tasks with different priorities running on a number of cores accessing shared resources, was defined to check the use of thread queues.
It required modelling the creation, initialisation, obtaining, and releasing of the semaphores.

Currently, it is an unfinished work, and the complexity of this case study makes it not feasible to complete it within the frame of the current RTEMS SMP project.
Difficulties, in determining thread queue state and how are these initialised, halted the progress of this case study. 

Nevertheless, a high-level abstract model of MrsP semaphores behaviour was implemented, allowing the generation of tests.
All the 1091 generated test scenarios from The MrsP Thread Queues study case were successful in the current version of RTEMS SMP.

The following two findings (classified as Minor) are applicable to the case study:

.. tabularcolumns:: |>{\centering\arraybackslash}m{0.17\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}
                    |m{0.60\textwidth}|

.. _fm-case-3-table:

.. table::  Formal methods case study 3 findings’
  :class: longtable

  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |Finding Number                   |Title                            |Recommendation                                                                                     |
  +=================================+=================================+===================================================================================================+
  |RTEMS-SMP-FM-002                 |Run function prototype name not  |In T_TEST_CASE prototype the name of run function does not match with run function prototype name. |
  |                                 |matching with call               |To keep consistency with other case studies, replace the name of run function prototype in         |
  |                                 |                                 |mrsp-threadq-model-run.h from RtemsModelMrsPThreadQ to RtemsModelMrsPThreadQ_Run.                  |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-FM-003                 |Unfinished work is deployed and  |Move all the unfinished work to a work-in-progress folder to avoid compilation problems.           |
  |                                 |causing compilation issues       |Test builder tools are deploying all .c files to model-0 and the conflicting ones need to be       |
  |                                 |                                 |manually removed after deployment.                                                                 |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+

Case Study 4: Barrier Manager
-----------------------------

Case study 4, which is a new case developed by a Master student Jerzy Jaśkuć :ref:`[RD-11]<[RD-11]>`, used Event Manager model as a reference.

The Barrier Manager provides a barrier for task synchronisation that can work in automatic or manual mode.
It is based in three directives involved with creating, naming and removing barriers and two with waiting and releasing these barriers.
All five directives are modelled generating 20 test scenarios, all succeeded in the current version of RTEMS SMP.

No findings were reported within the scope of case study 4.

Case Study 5: Message Manager
-----------------------------

Case study 5, which is a new case developed by a Master student Eoin Lynch :ref:`[RD-12]<[RD-12]>`, also used Event Manager model as a reference.

The Message Manager provides a dynamically sized message queue facility for task communication that can work in queueing (e.g., FIFO) or locality mode.
It is based four directives involved in creating, naming, and removing message queues and six with different ways to read, write and modify queues.
Only four directives were modelled generating 23 test scenarios, all succeeded in the current version of RTEMS SMP.

No findings were reported within the scope of case study 5.
