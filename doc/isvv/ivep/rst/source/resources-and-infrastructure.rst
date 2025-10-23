.. SPDX-License-Identifier: CC-BY-SA-4.0

.. Copyright (C) 2022 Critical Software SA

.. _resources-and-infrastructure:

Resources and Infrastructure
****************************

The activities of ISVV usually require a set of tools that should differ from the development. 
This section presents a set of tools that have been used in past ISVV projects and that are available
to be used for the current project.
This subsection identifies equipment and software tools that 
might be used by CRITICAL across the different activities of the project.

.. tabularcolumns:: |m{0.22\textwidth}
                    |m{0.73\textwidth}|

.. _ISVV-equipment:

.. table:: RTEMS SMP ISVV equipment
    :class: longtable

    +-----------------------+-----------------------------------------------------------------------------------------------------+
    |Equipment              |Purpose                                                                                              |
    +=======================+=====================================================================================================+
    |Version Control Server |Internally:                                                                                          |
    |                       |                                                                                                     |
    |                       |* Bitbucket Git server with user access control to all the source code and documentation used and    |
    |                       |  produced in the scope of this project. Bitbucket is a Git code management tool. Bitbucket gives    |
    |                       |  teams one place to plan projects, collaborate on code, test, documents and deploy.                 |
    |                       |                                                                                                     |
    |                       |Externally:                                                                                          |
    |                       |                                                                                                     |
    |                       |* (ESA) GitLab server (specific repository for RTEMS ISVV and access to be provided by ESA) will be  |
    |                       |  used as to exchange, manage and make available the project inputs and outputs.                     |
    +-----------------------+-----------------------------------------------------------------------------------------------------+
    |Bug Tracking Server    |Internally:                                                                                          |
    |                       |                                                                                                     |
    |                       |* The reference tool for issue and tasks management used by Critical Software is JIRA                |
    |                       |  (www.atlassian.com). It will be used as to manage project issues and tasks not requiring external  |
    |                       |  visibility.                                                                                        |
    |                       |                                                                                                     |
    |                       |Externally:                                                                                          |
    |                       |                                                                                                     |
    |                       |* (ESA) GitLab tickets (within the RTEMS ISVV project) will be used to report, discuss, approve      |
    |                       |  and manage the implementation of ISVV findings.                                                    |
    +-----------------------+-----------------------------------------------------------------------------------------------------+
    |Wiki Server            |Critical Software provides a wiki server for all projects. The wiki server is used to disseminate    |
    |                       |information within the project, internally.                                                          |
    +-----------------------+-----------------------------------------------------------------------------------------------------+
    |Windows 10 or          |Laptop used by the project team members to perform all the project activities. Project team members  |
    |GNU/Linux Laptop       |are free to choose between Windows 10 based and GNU/Linux based laptops.                             |
    +-----------------------+-----------------------------------------------------------------------------------------------------+

In terms of software tools, the consortium will use the same environment of the RTEMS SMP 
Qualification project team, except for the ones related to the ISVV tasks. The list of 
software tools to be considered for usage during the ISVV tasks is presented in the following 
table. For each tool, it is indicated its version, purpose and the licence type.

.. _ISVV-tools:

.. table::   RTEMS SMP ISVV tools
  :class: longtable

  +---------------------+-------+------------------------------------+---------------------+
  |Item                 |Ver.   |Purpose                             |Licence Type         |
  +=====================+=======+====================================+=====================+
  |Tortoise Git         |2.11.1 |Version control client              |Open-source Software |
  +---------------------+-------+------------------------------------+---------------------+
  |Logiscope            |6.0    |Complexity metrics computation      |Commercial           |
  +---------------------+-------+------------------------------------+---------------------+
  |RuleChecker C        |6.3    |Coding rules verification           |Commercial           |
  +---------------------+-------+------------------------------------+---------------------+
  |Microsoft Office     |365    |Word documents and Excel worksheets |Commercial           |
  +---------------------+-------+------------------------------------+---------------------+
  |Enterprise Architect |15     |UML design tool                     |Commercial           |
  +---------------------+-------+------------------------------------+---------------------+
  |Atlassian JIRA       |\-     |Issue tracking tool (web based)     |Commercial           |
  +---------------------+-------+------------------------------------+---------------------+
  |Atlassian Crucible   |\-     |Code review tool (web based)        |Commercial           |
  +---------------------+-------+------------------------------------+---------------------+
  |Understand Verifier  |\-     |Code Metrics tool                   |Commercial           |
  +---------------------+-------+------------------------------------+---------------------+
  |PolySpace Verifier   |4.1    |Static Analysis tool                |Commercial           |
  +---------------------+-------+------------------------------------+---------------------+
  |UCC                  |2015.12|Code Metrics tool                   |Open-source Software |
  +---------------------+-------+------------------------------------+---------------------+
  |CLOC                 |1.68   |Lines code count tool               |Open-source Software |
  +---------------------+-------+------------------------------------+---------------------+
  |Vine                 |1.0    |Assembly Code Analyser              |Open-source Software |
  +---------------------+-------+------------------------------------+---------------------+
  |WinMerge             |2.16   |Code Compare tool                   |Open-source Software |
  +---------------------+-------+------------------------------------+---------------------+
  |Cppcheck             |2.7    |Static Analysis tool                |Open-source Software |
  +---------------------+-------+------------------------------------+---------------------+
  |SonarQube            |8.9 LTS|Static Analysis tool                |Commercial           |
  +---------------------+-------+------------------------------------+---------------------+
