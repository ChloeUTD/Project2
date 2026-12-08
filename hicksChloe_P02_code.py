import maya.cmds as cmds


# Add cylinder count, twist degree, and curve parameters
class MeshCreation():

    def __init__(self, count=5):
        # Instance variables from parameters:
        # cylinder count, twist degree (start angle attribute), curve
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


class UICreation():

    def __init__(self):
        pass


def main():
    # Runs the classes and makes an instance
    mesh = MeshCreation()
    mesh.create_cylinders()
    mesh.combine_cylinders()
    mesh.deform_to_curve()


if __name__ == "__main__":
    main()
