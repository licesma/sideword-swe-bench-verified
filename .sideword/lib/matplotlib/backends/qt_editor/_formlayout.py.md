---
style: numpy
---

## __version__ {lead}
History:
1.0.10: added float validator (disable "Ok" and "Apply" button when not valid)
1.0.7: added support for "Apply" button
1.0.6: code cleaning

## ColorButton {doc}

    Color choosing push button
    

## to_qcolor {doc}
Create a QColor from a matplotlib color

## to_qcolor#try/except:ValueError/return {trail}
return invalid QColor

## ColorLayout {doc}
Color-specialized QLineEdit layout

## ColorLayout.update_color#assign:self.colorbtn.color {trail}
defaults to black if not qcolor.isValid()

## font_is_installed {doc}
Check if font is installed

## tuple_to_qfont {doc}

    Create a QFont from tuple:
        (family [string], size [int], italic [bool], bold [bool])
    

## FontLayout {doc}
Font selection

## FontLayout.family {lead}
Font family

## FontLayout.size {lead}
Font size

## FontLayout.italic {lead}
Italic or not

## FontLayout.bold {lead}
Bold or not

## FormWidget.__init__ {doc}

        Parameters
        ----------
        data : list of (label, value) pairs
            The data to be edited in the form.
        comment : str, optional

        with_margin : bool, optional, default: False
            If False, the form elements reach to the border of the widget.
            This is the desired behavior if the FormWidget is used as a widget
            alongside with other widgets such as a QComboBox, which also do
            not have a margin around them.
            However, a margin can be desired if the FormWidget is the only
            widget within a container, e.g. a tab in a QTabWidget.
        parent : QWidget or None
            The parent widget.
        

## FormWidget.get_dialog {doc}
Return FormDialog instance

## FormWidget.setup#for:label, value in self.data/if:label is None and value is None/call:self.formlayout.addRow {lead}
Separator: (None, None)

## FormWidget.setup#for:label, value in self.data/if:label is None and value is None/elif:label is None/call:self.formlayout.addRow {lead}
Comment

## FormWidget.setup#for:label, value in self.data/if:label is None and value is None/elif:isinstance(value, (list, tuple))/assign:selindex {lead}
Note: get() below checks the type of value[0] in self.data so
it is essential that value gets modified in-place.
This means that the code is actually broken in the case where
value is a tuple, but fortunately we always pass a list...

## FormWidget.get#for:index, (label, value) in enumerate(self.data)/if:label is None/continue {lead}
Separator / Comment

## FormDialog {doc}
Form Dialog

## FormDialog.__init__#if:isinstance(data[0][0], (list, tuple)) {lead}
Form

## FormDialog.__init__#assign:self.bbox {lead}
Button box

## FormDialog.get {doc}
Return form result

## fedit {doc}

    Create form dialog and return result
    (if Cancel button is pressed, return None)

    data: datalist, datagroup
    title: string
    comment: string
    icon: QIcon instance
    parent: parent QWidget
    apply: apply callback (function)

    datalist: list/tuple of (field_name, field_value)
    datagroup: list/tuple of (datalist *or* datagroup, title, comment)

    -> one field for each member of a datalist
    -> one tab for each member of a top-level datagroup
    -> one page (of a multipage widget, each page can be selected with a combo
       box) for each member of a datagroup inside a datagroup

    Supported types for field_value:
      - int, float, str, unicode, bool
      - colors: in Qt-compatible text form, i.e. in hex format or name (red,...)
                (automatically detected from a string)
      - list/tuple:
          * the first element will be the selected index (or value)
          * the other elements can be couples (key, value) or only values
    

## fedit#if:QtWidgets.QApplication.startingUp() {lead}
Create a QApplication instance if no instance currently exists
(e.g., if the module is used directly from the interpreter)

## datalist {lead}
--------- datalist example

## datagroup {lead}
--------- datagroup example

## <module>#if:__name__ == "__main__"/assign:datalist~2 {lead}
--------- datagroup inside a datagroup example
