.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _risks_assumptions:

-----
Risks
-----

This section details the risks that were anticipated by CRITICAL Software at the start of the activities regarding RTEMS SMP Independent Validation.
At the current issue of this plan, these risks were already overcome/closed.

The following risks related with the Independent Validation activities have been identified.

.. tabularcolumns:: |m{0.05\textwidth}
                    |m{0.39\textwidth}
                    |m{0.11\textwidth}
                    |m{0.39\textwidth}|

.. table::  Independent validation risks
  :class: longtable

  +-----+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
  |ID   |RISK DESCRIPTION                                                                                                                                                      |RISK     |MITIGATION STRATEGY                                                                                                                                      |
  |     |                                                                                                                                                                      |OWNER    |                                                                                                                                                         |
  +=====+======================================================================================================================================================================+=========+=========================================================================================================================================================+
  |R-02 |Remote tests execution (and tests set-up / preparation):                                                                                                              |CRITICAL |Besides the access to the testing environment the ISVV team would also require the following to minimize the risks associated to the testing environment:|
  |     |                                                                                                                                                                      |Software |                                                                                                                                                         |
  |     |- A full IVA campaign is foreseen. In ISVV terms this means that only additional / complementary (w.r.t. regular qualification) validation-oriented tasks are planned.|         |- Identification of testing environment experts to support the ISVV team.                                                                                |
  |     |                                                                                                                                                                      |         |                                                                                                                                                         |
  |     |- IVA will need access to SIS + GR712RC + GR740 (permanent access should be ensured when the IVA tasks are started).                                                  |         |- Access granted and tested to the test environment at least one month before the start of the IVA activities.                                           |
  |     |                                                                                                                                                                      |         |                                                                                                                                                         |
  |     |- Remote access might have limitations or restrictions anyway.                                                                                                        |         |- ISVV team should be able to also execute some existing and documented tests, one month before the start of the IVA activities.                         |
  +-----+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+---------+---------------------------------------------------------------------------------------------------------------------------------------------------------+
