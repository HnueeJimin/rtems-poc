.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _test_results:

--------------------------------------
Software Validation Test Results
--------------------------------------

Within :ref:`Annex A<annex-A>`, a workbook (CSW-RTEMSISVV-2022-TCS-02711_9-test-specification-worksheet) that goes along with this report is described.
This workbook was initially presented within the Independent Validation Plan :ref:`[AD-3]<[AD-3]>`.
At the time, its main purpose was to present each Independent Validation Test Case Specification.
Now, that the validation campaign has been executed, that workbook has been appended with execution information and each test case result and findings.
Within this section, a summary of that annex and validation campaign is presented.

The tests have been executed internally in the simulator. Externally the tests were executed in the GR712RC and GR740 boards within ESA's provided execution environment.
During the Independent Validation campaign, the tests have been categorised according to their implementation and execution status.
The following execution statuses have been used:


.. tabularcolumns:: |m{0.28\textwidth}
                    |m{0.68\textwidth}|

.. _table_exec_sum:
		    
.. table:: Test execution status
   :class: longtable

   +------------------------+-------------------------------------------------------+
   |Test Execution Status   |Descriptions                                           |
   +========================+=======================================================+
   |Not Started             |The Test Case implementation has not yet been started. |
   +------------------------+-------------------------------------------------------+
   |Implementation On-going |The Test Case implementation has been started.         |
   +------------------------+-------------------------------------------------------+
   |Coded but not Executed  |The Test Case has been coded but has not been executed.|
   +------------------------+-------------------------------------------------------+
   |Debug Execution         |Dry runs took place for the Test Case, but a final     |
   |                        |outcome is not yet available.                          |
   +------------------------+-------------------------------------------------------+
   |Failure                 |The Test Case has been executed and pass/fail criteria |
   |                        |is not fulfilled.                                      |
   +------------------------+-------------------------------------------------------+
   |Successful              |The Test Case has been executed and pass/fail criteria |
   |                        |is fully fulfilled.                                    |
   +------------------------+-------------------------------------------------------+
   |Withdrawn               |The Test Case has been excluded from the test campaign.|
   |                        |In these cases, a rational is provided.                |
   +------------------------+-------------------------------------------------------+

.. _res_summary:

Test Cases Result Summary
=========================

The first ten cases assert the behaviour and functionality provided by the main RTEMS managers that the QDP provides.
The next four assert and demonstrate several of the available locking algorithms.
All of those try to partially address findings regarding the previously existent QDP test suite, whose focus has been mostly at the function level
and missed to assert overall scenarios and functionalities.
The following eight tests try to clarify the severity and what really happens when undefined behaviour configurations (listed like that in some requirements) are executed.
Finally, the last test exerts the hardware for SMP configurations.


:numref:`table_results_sum` presents the list of these 23 test cases (that have been executed in the scope of the Independent Validation activities) and their execution status:

.. tabularcolumns:: |m{0.24\textwidth}
                    |m{0.34\textwidth}
		    |m{0.11\textwidth}
		    |m{0.20\textwidth}|

.. _table_results_sum:
		    
.. table:: Test execution summary
   :class: longtable

   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |Test Case ID         |Test Case Name                                                         |Status          |Findings         |
   +=====================+=======================================================================+================+=================+
   |RTEMS-SMP-IVA-TCS-01 |Basic SMP                                                              |Successful      | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-02 |Core Affinity                                                          |Successful      | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-03 |Semaphores                                                             |Successful [1]_ | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-04 |Messages                                                               |Successful [1]_ | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-05 |Priorities                                                             |Successful [1]_ | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-06 |Rate Monotonic                                                         |Successful [1]_ | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-07 |Timer                                                                  |Successful [1]_ | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-08 |Timer Server                                                           |Failure [2]_    |RTEMS-SMP-VAL-01 |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-09 |Timer Server - Default Priority                                        |Failure [2]_    |RTEMS-SMP-VAL-01 |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-10 |Barrier Manager                                                        |Successful      | \-              |
   |                     |                                                                       |:sup:`1`        |                 |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-11 |Protected Objects - MrsP (SMP feature)                                 |Successful      | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-12 |Protected Objects - OMIP (SMP feature)                                 |Successful      | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-13 |Protected Objects - Priority Inheritance                               |Successful      | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-14 |Protected Objects - Immediate Ceiling Priority                         |Successful      | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-15 |Pre-qualified functions with "undefined behaviour" - Clock Manager     |Failure [3]_    |RTEMS-SMP-VAL-05 |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-16 |Pre-qualified functions with "undefined behaviour" - Task Manager      |Successful      | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-17 |Pre-qualified functions with "undefined behaviour" - Barrier Manager   |Successful      | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-18 |Pre-qualified functions with "undefined behaviour" - Event Manager     |Successful      | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-19 |Pre-qualified functions with "undefined behaviour" - Message Manager   |Successful      | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-20 |Pre-qualified functions with "undefined behaviour" - Partition Manager |Successful      | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-21 |Pre-qualified functions with "undefined behaviour" - Semaphore Manager |Successful [4]_ | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-22 |Pre-qualified functions with "undefined behaviour" - Base Definitions  |Successful      | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+
   |RTEMS-SMP-IVA-TCS-23 |Hardware Specific SMP Configurations                                   |Successful [5]_ | \-              |
   +---------------------+-----------------------------------------------------------------------+----------------+-----------------+

.. [1] Although execution on both the physical boards meet margins flawlessly, the execution of this test on the
   SPARC/RISCV Instruction Simulator (SIS) exceeded a bit those margins for some of the checks regarding timings.
   This has not been considered a test case failure, as it is somehow expected that logic and calculations outcomes
   are exactly the same, either in simulation or in the actual environment, but for timing aspects, it is somehow expected
   that the simulated environment can’t fully/exactly mimic the target systems.

.. [2] It is not possible to run the test in the current conditions. The implementation of rtems_timer_initiate_server uses
   rtems_task_create and with the current configuration does not compile. The documentation about rtems_task_create is contradictory:
   
   - The space profile definition document excludes it (page 15).
   
   - The software configuration file says it is pre-qualified (page 27).
   
   - But only usable when a stack allocator is manually implemented.

   Refer also to RTEMS-SMP-VAL-001.

.. [3] Calling the functions under testing with a null pointer causes an attempt to access memory location 0,
   although the test report as PASS on GR740, on GR712RC this attempt raises a trap. Refer also to ISVV Finding RTEMS-SMP-VAL-005.

.. [4] In the previous IVA campaign, for QDP release 4, RTEMS-SMP-VAL-004 was open on it. In the meanwhile for QDP release 5,
   semaphore_create, semaphore_flush and semaphore_set_priority documentation has been updated/corrected as to clarify previous
   references to undefined behaviour, as on some cases the functions will run with default values,
   but in other cases the functions will return an error.

.. [5] As justified within this test case notes, this test has only been run for the GR740 board, since this Test Case is highly dependent
   on the configurations supported by the hardware.
