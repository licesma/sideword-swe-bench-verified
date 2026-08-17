---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## ReportsHandlerMixIn {doc}
A mix-in class containing all the reports and stats manipulation
    related methods for the main lint class.
    

## ReportsHandlerMixIn.report_order {doc}
Return a list of reporters.

## ReportsHandlerMixIn.register_report {doc}
Register a report.

        :param reportid: The unique identifier for the report
        :param r_title: The report's title
        :param r_cb: The method to call to make the report
        :param checker: The checker defining the report
        

## ReportsHandlerMixIn.enable_report {doc}
Enable the report of the given id.

## ReportsHandlerMixIn.disable_report {doc}
Disable the report of the given id.

## ReportsHandlerMixIn.report_is_enabled {doc}
Is the report associated to the given identifier enabled ?

## ReportsHandlerMixIn.make_reports {doc}
Render registered reports.
