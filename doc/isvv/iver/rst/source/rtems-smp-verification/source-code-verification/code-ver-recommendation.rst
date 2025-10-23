.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _code-ver-recommendations:

Recommendations
---------------

Focussing on the major findings, the table below summarises their associated recommendations:


.. tabularcolumns:: |>{\centering\arraybackslash}m{0.17\textwidth}
                    |>{\centering\arraybackslash}m{0.15\textwidth}
                    |m{0.60\textwidth}|

.. _isvv-major-findings-code-ver-table:

.. table::  ISVV major findings’ (regarding source code)
  :class: longtable

  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |Finding Number                   |Title                            |Recommendation                                                                                     |
  +=================================+=================================+===================================================================================================+
  |RTEMS-SMP-CODE-VER-001           |File below the 30% target for    |Add more comments to properly contextualise what is coded.                                         |
  |                                 |Comments Frequency               |                                                                                                   |
  |                                 |                                 |Please note that C linker files can also be commented                                              |
  |                                 |                                 |(https://sourceware.org/binutils/docs-2.25/ld/Script-Format.html#Script-Format).                   |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |PS: Given that the SW under analysis is a complex operating system, with a considerable amount of  |
  |                                 |                                 |features, which is meant to be reused/integrated by all European space industry and that it might  |
  |                                 |                                 |need to be configured/tailored to each mission specific needs, one has set this to Major rather    |
  |                                 |                                 |than just Minor.                                                                                   |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-002           |Target below 10 of Cyclomatic    |Re-access RfW-QDP-02 and if one can make some of these functions simpler (e.g., by splitting those |
  |                                 |Complexity not met               |into several simpler ones which call each other).                                                  |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |One can also refer to ‘Metrics’ sheet where for instance Cyclomatic Complexity without cases is    |
  |                                 |                                 |also listed (yet values for both metrics are not that different).                                  |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-003           |Missing Includes                 |Clarify why these are outside rtems-qual-only directory and check if these need to be moved.       |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-010           |TODO section left undone         |Verify whether this section should be done, and remove the comment if not.                         |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-011           |FIXME                            |Verify whether this section should be fixed, and remove the comment if not.                        |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-014           |Macro wrongly defined            |Consider analysing this table and rechecking the addresses.                                        |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |Consider analysing this table and check if the address isn't 0x1f000000U instead of 0x7f000000U.   |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |Please verify which one is correct, the table or its description and verify if the address in the  |
  |                                 |                                 |code is correct.                                                                                   |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-018           |Deprecated Functions             |Consider removing these functions.                                                                 |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-023           |Code not in accordance with      |Consider Reviewing and fixing either the implementation or the comments.                           |
  |                                 |comments                         |                                                                                                   |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-026           |Function defined in header file  |Consider declaring the functions in a header file and defining them in a source file (section      |
  |                                 |                                 |6.3.1.4 of the RTEMS Software Engineering).                                                        |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |Consider declaring and defining the function at the start of a source file instead of a header     |
  |                                 |                                 |file.                                                                                              |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |Consider declaring the function in a header file and defining it in a source file or set them as   |
  |                                 |                                 |inline functions if appropriate, seeing this is a ``*impl.h`` file as mentioned in section 6.3.1.4 |
  |                                 |                                 |of the RTEMS Software Engineering.                                                                 |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-027           |Function Declaration not found   |Consider declaring the function in a header file and defining it in a source file.                 |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-028           |Unused input parameter           |Consider removing the input parameter if not needed.                                               |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-029           |Input validity unchecked         |Consider checking if the function inputs are valid before accessing them. For the "vector" input,  |
  |                                 |                                 |check if the already existing function bsp_interrupt_is_valid_vector() is a valid option.          |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-030           |Wrong data type                  |Consider changing the return data type to the correct one.                                         |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-032           |Output value not assigned        |Consider returning all the output values that are specified by the SDD.                            |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |Consider defining an output variable to check if the value/code returned by the called function is |
  |                                 |                                 |desirable.                                                                                         |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-033           |Wrong output type                |Consider checking and fixing the functions to return the desired data type.                        |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-035           |Unreachable code                 |Consider removing this code if it is supposed to never be used.                                    |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-036           |Unchecked boundaries             |Consider checking if regs is a NULL pointer or not before calling the function.                    |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |Consider checking for overflow situations and acting accordingly.                                  |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |Consider checking if the value of the input parameter is within the array boundaries.              |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |Consider checking if the value of the input parameter is greater than zero if zero is a possible   |
  |                                 |                                 |value for the sample_count variable.                                                               |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-038           |Redundant assign                 |Consider removing this line from the if condition.                                                 |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-041           |Variable not initialized in any  |Consider initializing these pointer variables.                                                     |
  |                                 |file                             |                                                                                                   |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-042           |Variable type not verifiable     |Consider include these files in the RTEMS verification scope.                                      |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-043           |Global variable declared/defined |Consider declaring the variables in a header file and defining them in source files.               |
  |                                 |in the wrong file                |                                                                                                   |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-044           |Code for test software           |Consider removing this coding if it should only be used for testing.                               |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-046           |Division not tested for zero     |Consider if value dividing is different from zero in order to proceed with the arithmetic          |
  |                                 |                                 |operation.                                                                                         |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-048           |Elements outside of the          |Consider including the files of the missing information in the scope of this RTEMS activity.       |
  |                                 |qualification scope              |                                                                                                   |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-049           |Recursive calls of functions     |This should not occur due to the criticality of the system.                                        |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |Recursion is a powerful tool, but it can be tricky to get right. Getting it wrong can lead to stack|
  |                                 |                                 |overflow errors and cause system problems. Even when you do get it right, recursive code can be    |
  |                                 |                                 |difficult to understand, perhaps leading to maintenance problems in the future.                    |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |It violates:                                                                                       |
  |                                 |                                 |MISRA C:2004, 16.2 - Functions shall not call themselves, either directly or indirectly.           |
  |                                 |                                 |MISRA C:2012, 17.2 - Functions shall not call themselves, either directly or indirectly.           |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |Consider removing recursive function calls.                                                        |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-050           |Unchecked conversion             |Consider checking if the conversion if being performed correctively.                               |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-052           |#pragmas to ignore warnings      |Comments shall be updated as to explain why one can ignore the warnings rather than just listing   |
  |                                 |                                 |what #pragmas do.                                                                                  |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-054           |Obsolete function called         | In C99 and later it is recommended to use a variable length array instead.                        |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-057           |Function returning unchanged     |Consider re-writing these functions to return void.                                                |
  |                                 |function input                   |                                                                                                   |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-058           |Incomplete statement             |Revise this statement, because the lack of a semicolon might break the code.                       |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-071           |Confusing #IF 1 clause           |Verify if this '#if 1' clause is needed here, and remove if not. Clarify also the possible error.  |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-073           |Low power workaround             |It should at least exist an explanation for why is it acceptable to use %sp in this situation, even|
  |                                 |                                 |against the recommendation of Gaisler.                                                             |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-074           |goto statements                  |Use of goto can be simply avoided using break and continue statements.                             |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-075           |Different code compiled/generated|On one hand (e.g. for performance reasons), it might be good to have additional checks (e.g. for   |
  |                                 |just for static analysis         |function inputs) only in preparatory builds and not in the one generating the flight binary for a  |
  |                                 |                                 |mission. On other hand, static analysis tools outcomes will not be fully representative of the     |
  |                                 |                                 |generated flight SW.                                                                               |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |So, the suggestion is to remove this static analysis compilation flag from the code and from static|
  |                                 |                                 |analysis build configuration.                                                                      |
  |                                 |                                 |                                                                                                   |
  |                                 |                                 |If the previous recommendation is not a feasible option, as another alternative, one can recommend |
  |                                 |                                 |preparatory compilations to be done with this compilation flag active, but that would not resolve  |
  |                                 |                                 |the non full representative issue of the static analysis.                                          |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-076           |"!", "&&" or "||" operand should |Converting a pointer to bool to check if it is null is idiomatic and is allowed. Consider          |
  |                                 |have type "bool".                |converting this situations.                                                                        |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-077           |Missing explicit cast            |Results of ~ and << operations on operands of underlying types unsigned char and unsigned short    |
  |                                 |                                 |should immediately be cast to the operand's underlying type.                                       |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-078           |Bitwise operator applied to a    |Most built-in bitwise operators (~, >>, >>=, &, &=, ^, ^=, ``|``, and ``|=``) have                 |
  |                                 |signed operand                   |implementation-dependent results when performed on signed operands, and bitwise left shift (<< and |
  |                                 |                                 |<<=) has undefined behaviour when performed on negative operands. Therefore bitwise operations     |
  |                                 |                                 |should not be performed on signed operands.                                                        |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-079           |Hazardous cast                   |Function pointers should not be converted to any other type.                                       |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+
  |RTEMS-SMP-CODE-VER-083           |Requirement not fully implemented|Implement the missing part of the requirement and correct related test.                            |
  +---------------------------------+---------------------------------+---------------------------------------------------------------------------------------------------+


For further details on each ISVV finding regarding source code verification, please refer to :ref:`Annex B.3<annex_b3>`.

