import maya.cmds as cmds
import PySide6 as QtWidgets
import PySide6 as QtCore
import PySide6 as QtGui
from shiboken6 import wrapInstance
from maya import OpenMayaUI as omui
from PySide6.QtWidgets import QWidget, QHBoxLayout, QFormLayout
from PySide6.QtWidgets import QDialog, QVBoxLayout, QLineEdit, QPushButton

def get_maya_main_win():
    """Return the Maya main window widget"""
    main_window = omui.MQtUtil.mainWindow()
    return wrapInstance(int(main_window), QWidget)


# Add cylinder count, twist degree, and curve parameters
class MeshCreation():

    def __init__(self, count=5):
        # Instance variables from parameters:
        self.cylinder_count = count
        # Class instance variables
        self.cylinder_list = []
        self.attr_name_list = []
        self.obj_name_list = []
        self.obj_combined_name = ""
        self.attr_combined_name = ""
        self.curve = cmds.ls(sl=True)

    # Mesh manipulation functions: functions directly creating or interacting
    # with the mesh
    def create_cylinders(self):
        """Create and subdivide cylinders then assign to cylinder and name
        list """
        # function variables:
        current_index = 0
        subdivision_value = 40
        print(self.cylinder_count)
        for i in range(self.cylinder_count):
            new_cylinder = cmds.polyCylinder()[0]
            attr_current_name = self.get_name(node=True)
            obj_current_name = self.get_name()
            self.attr_name_list.append(attr_current_name)
            self.obj_name_list.append(obj_current_name)
            match current_index:
                case 0:
                    cmds.setAttr(f"{attr_current_name}.subdivisionsHeight",
                                 subdivision_value)
                    # cmds.delete(obj_current_name, ch=True)
                    cmds.makeIdentity(apply=True, t=1, r=1, s=1)
                    self.cylinder_list.append(new_cylinder)
                case 1:
                    cmds.setAttr(f"{attr_current_name}.subdivisionsHeight",
                                 subdivision_value)
                    cmds.move(2, x=True)
                    # cmds.delete(obj_current_name, ch=True)
                    cmds.makeIdentity(apply=True, t=1, r=1, s=1)
                    self.cylinder_list.append(new_cylinder)
                case 2:
                    cmds.setAttr(f"{attr_current_name}.subdivisionsHeight",
                                 subdivision_value)
                    cmds.move(2, z=True)
                    # cmds.delete(obj_current_name, ch=True)
                    cmds.makeIdentity(apply=True, t=1, r=1, s=1)
                    self.cylinder_list.append(new_cylinder)
                case 3:
                    cmds.setAttr(f"{attr_current_name}.subdivisionsHeight",
                                 subdivision_value)
                    cmds.move(-2, x=True)
                    # cmds.delete(obj_current_name, ch=True)
                    cmds.makeIdentity(apply=True, t=1, r=1, s=1)
                    self.cylinder_list.append(new_cylinder)
                case 4:
                    cmds.setAttr(f"{attr_current_name}.subdivisionsHeight",
                                 subdivision_value)
                    cmds.move(-2, z=True)
                    # cmds.delete(obj_current_name, ch=True)
                    cmds.makeIdentity(apply=True, t=1, r=1, s=1)
                    self.cylinder_list.append(new_cylinder)
            current_index += 1

    def combine_cylinders(self):
        """Select cylinders and combine mesh"""
        for i in range(self.cylinder_count):
            cmds.select(self.obj_name_list[i], add=True)

        cmds.polyUnite()
        self.obj_combined_name = self.get_name()
        cmds.delete(self.obj_combined_name, ch=True)
        cmds.makeIdentity(apply=True, t=1, r=1, s=1)
        cmds.scale(7, y=True)
        cmds.rotate(90, z=True)
        cmds.makeIdentity(apply=True, t=1, r=1, s=1)
        cmds.delete(self.obj_combined_name, ch=True)

    def deform_to_curve(self):
        """Apply cylinders to selected curvewarp"""
        cmds.select(self.obj_combined_name, self.curve[0])
        curve_warp = cmds.createCurveWarp(self.obj_combined_name, self.curve)
        cmds.setAttr(f"{curve_warp}.keepLength", 0)

    # Utility Functions: Functions that assist other functions to keep code
    # short.
    def get_name(self, node=False):
        """Retrieve name of the currently selected object or its poly node"""
        selected = cmds.ls(selection=True)

        if selected:
            obj_name = selected[0]

        if node:
            final_name = "poly" + obj_name[1:]
        else:
            final_name = obj_name
        return final_name




class UICreation(QDialog):

    def __init__(self):
        super(UICreation, self).__init__(parent=get_maya_main_win())
        self.setWindowTitle("Create a cable")
        self.resize(500, 500)
        self._define_widgets()
        self._connect_signals()
        self._create_layout()


    def _define_widgets(self):
        self.cylinder_num_edit = QLineEdit("5")
        self.create_btn = QPushButton("Create")
        self.cylinder_num_edit.setInputMask("9")
        self._handle_input()

    def _connect_signals(self):
        self.cylinder_num_edit.editingFinished.connect(self._handle_input)
        self.create_btn.clicked.connect(lambda: self._create_cables(self.cylinder_num_input))

    def _handle_input(self):
        """Converts input text to number"""
        self.cylinder_num_input = int(self.cylinder_num_edit.text())

    def _create_layout(self):
        self.main_layout = QFormLayout()
        self.main_layout.addRow("Number of Wires, 1-5:",
                                self._create_row_layout(field=self.cylinder_num_edit))
        self.main_layout.addWidget(self.create_btn)
        self.setLayout(self.main_layout)

    def _create_row_layout(self, field):
        """Create row layout for editable parameters"""
        row = QHBoxLayout()
        row.addWidget(field)
        return row

    def has_curve_selected(self):
        curve_selected = False
        selection = cmds.ls(selection=True)
        if not selection:
            return False

        current_selection = cmds.listRelatives(selection, shapes=True, fullPath=True) or []
        curves = cmds.ls(current_selection, type="nurbsCurve")
        if curves:
            curve_selected = True

        return curve_selected

    def _create_cables(self, cyl_num):
        if self.has_curve_selected():
            if cyl_num > 0 and cyl_num < 6:
                mesh = MeshCreation(count=cyl_num)
                mesh.create_cylinders()
                mesh.combine_cylinders()
                mesh.deform_to_curve()
            else:
                print("Please enter a number from 1 - 5")
        else:
            print("Please select a curve")


def main():
    # Runs the classes and makes an instance
    pass

if __name__ == "__main__":
    main()
