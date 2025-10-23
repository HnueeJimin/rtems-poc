.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _recommendations_subsection:


Recommendations
---------------

Focussing on the major findings, the table below summarises their associated recommendations:


.. tabularcolumns:: |>{\centering\arraybackslash}m{0.17\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}
                    |m{0.60\textwidth}|

.. _major-findings-req-table:

.. table::  ISVV major findings’ (regarding requirements)
  :class: longtable

  +-------------------------+-------------------------+--------------------------------------------------+
  |Finding Number           |Finding Title            |Recommendation                                    |
  +=========================+=========================+==================================================+
  |RTEMS-SMP-REQ-VER-004    |Incomplete requirements  |Re-write **"functional-type: action"**            |
  |                         |                         |specifications to the following format:           |
  |                         |                         |                                                  |
  |                         |                         |"When <something>, then the hereafter             |
  |                         |                         |pre-conditions, post-conditions <, skip-reasons>  |
  |                         |                         |and transition-map must be considered."           |
  |                         |                         |                                                  |
  |                         |                         |Where "pre-conditions, post-conditions and        |
  |                         |                         |transition-map" are subsections of                |
  |                         |                         |"functional-type: action" specifications.         |
  +-------------------------+-------------------------+--------------------------------------------------+
  |RTEMS-SMP-REQ-VER-008    |Undefined behaviour      |Search for all occurrences of "undefined          |
  |                         |                         |behaviour" and specify protections so that these  |
  |                         |                         |cases are not possible to occur.                  |
  +-------------------------+-------------------------+--------------------------------------------------+
  |RTEMS-SMP-REQ-VER-010    |No requirements          |There are no requirements within sections 6.4     |
  |                         |                         |(Operational); 6.5 (Resources); 6.7 (Security and |
  |                         |                         |privacy); 6.8 (Portability); 6.10 (Software       |
  |                         |                         |reliability); 6.11 (Maintainability); 6.12        |
  |                         |                         |(Safety); 6.13 (Software configuration and        |
  |                         |                         |delivery); 6.14 (Data definition and database);   |
  |                         |                         |6.15 (Human factors related); 6.16 (Adaptation and|
  |                         |                         |installation). No Logical and Computational Model |
  |                         |                         |as well (Chapter 9).                              |
  |                         |                         |                                                  |
  |                         |                         |Verify whether any requirements are actually      |
  |                         |                         |needed for any of these chapters. If not, provide |
  |                         |                         |a valid justification within those chapters.      |
  +-------------------------+-------------------------+--------------------------------------------------+
  |RTEMS-SMP-REQ-VER-018    |Items out of the         |Clean ICD of features which are not meant to be   |
  |                         |pre-qualified feature set|used in for flight SW.                            |
  |                         |                         |                                                  |
  |                         |                         |                                                  |
  +-------------------------+-------------------------+--------------------------------------------------+
  |RTEMS-SMP-REQ-VER-022    |Performance limits       |Filter the performance data according to the board|
  |                         |                         |and SMP/INI config of each SRS.                   |
  |                         |                         |                                                  |
  |                         |                         |Also add the units that those values represent.   |
  +-------------------------+-------------------------+--------------------------------------------------+
  |RTEMS-SMP-REQ-VER-037    |Missing interfaces       |Check if the list of interfaces within            |
  |                         |                         |spec:/rtems/type/if/group needs to be updated not |
  |                         |                         |to mention Interfaces not described in the ICD, or|
  |                         |                         |if the missing interfaces need to be added to ICD.|
  +-------------------------+-------------------------+--------------------------------------------------+
  |RTEMS-SMP-REQ-VER-041    |Units for data           |Search for all occurrences of "-size" and detail  |
  |                         |representing a physical  |the units when these are not mentioned.           |
  |                         |quantity                 |                                                  |
  +-------------------------+-------------------------+--------------------------------------------------+
  |RTEMS-SMP-REQ-VER-042    |Memory budgets           |Add requirements regarding memory size constrains.|
  +-------------------------+-------------------------+--------------------------------------------------+


For further details on each ISVV finding regarding requirements verification, please refer to :ref:`Annex B.1<annex_b1>`.



