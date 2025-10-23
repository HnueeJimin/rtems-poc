.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _observations:

------------
Observations
------------

This test battery went beyond what is performed in a normal ISVV procedure, having tested the majority of the system managers,
locking algorithms, and hardware-specific configurations.

The timer server manager presented problems during development. It is not currently usable without defining a custom stack allocator. [7]_ 

As reported in a previous requirements verification finding (RTEMS-SMP-REQ-VER-008), both the Software Requirements Specification (SRS) and
Interface Control Document (ICD), refers to several undefined behaviours for function configurations or calls.
To further access the impacts of those undefined behaviours, these cases were further tested.
There were cases where in case of conflicting configurations, the RTEMS SMP behave with a default configuration, and others where it returned an error code.
The documentation in QDP release 5 has been updated to describe the exact behaviour in every case. [8]_
The test for undefined behaviour on the clock manager functions (RTEMS-SMP-IVA-TCS-15) revealed that the undefined behaviour is due to a lack of input
validation on those directives, leading to an access attempt to memory location 0. [9]_

During tests cases specification it was also noticed that documentation was sometimes inconsistent or incomplete. [10]_

Only three findings remain open. With the exceptions of the raised problems,
the verified software seems mature and robust.

.. [7]   This has been reported within the RTEMS-SMP-VAL-01 finding (refer to dedicated sheet of :ref:`Annex B<annex-B>`).

.. [8]   This has been reported within the RTEMS-SMP-VAL-04 finding (refer to dedicated sheet of :ref:`Annex B<annex-B>`).

.. [9]   This has been reported within the RTEMS-SMP-VAL-05 finding (refer to dedicated sheet of :ref:`Annex B<annex-B>`).

.. [10]  This has been reported within the RTEMS-SMP-VAL-02 (meanwhile corrected) and RTEMS-SMP-VAL-03
   findings (refer to dedicated sheet of :ref:`Annex B<annex-B>`).
