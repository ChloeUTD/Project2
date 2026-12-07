import maya.cmds as cmds


# Add cylinder count, twist degree, and curve parameters
class MeshCreation():

    def __init__(self, count=5, twist=-180):
        # Instance variables from parameters:
        # cylinder count, twist degree (start angle attribute), curve
        self.cylinder_count = count
        self.twist_degree = twist
        # Class instance variables
        self.cylinder_list = []
        self.name_list = []
        self.combined_name = ""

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
            current_name = self.get_name()
            self.name_list.append(current_name)
            match current_index:
                case 0:
                    cmds.setAttr(f"{current_name}.subdivisionsHeight",
                                 subdivision_value)
                    cmds.delete(current_name, ch=True)
                    cmds.makeIdentity(apply=True, t=1, r=1, s=1)
                    self.cylinder_list.append(new_cylinder)
                case 1:
                    cmds.setAttr(f"{current_name}.subdivisionsHeight",
                                 subdivision_value)
                    cmds.move(2, x=True)
                    cmds.delete(current_name, ch=True)
                    cmds.makeIdentity(apply=True, t=1, r=1, s=1)
                    self.cylinder_list.append(new_cylinder)
                case 2:
                    cmds.setAttr(f"{current_name}.subdivisionsHeight",
                                 subdivision_value)
                    cmds.move(2, z=True)
                    cmds.delete(current_name, ch=True)
                    cmds.makeIdentity(apply=True, t=1, r=1, s=1)
                    self.cylinder_list.append(new_cylinder)
                case 3:
                    cmds.setAttr(f"{current_name}.subdivisionsHeight",
                                 subdivision_value)
                    cmds.move(-2, x=True)
                    cmds.delete(current_name, ch=True)
                    cmds.makeIdentity(apply=True, t=1, r=1, s=1)
                    self.cylinder_list.append(new_cylinder)
                case 4:
                    cmds.setAttr(f"{current_name}.subdivisionsHeight",
                                 subdivision_value)
                    cmds.move(-2, z=True)
                    cmds.delete(current_name, ch=True)
                    cmds.makeIdentity(apply=True, t=1, r=1, s=1)
                    self.cylinder_list.append(new_cylinder)
            current_index += 1

    def twist_cylinders(self):
        """Select cylinders and combine mesh, then apply twist deformer"""
        # For i in range(cylinder count):
        #   cmds.select(name_list[i], add=True)
        #
        # cmds.polyUnite()
        # self.combined_name = get_name()
        # cmds.delete(self.combined_name, ch=True)
        # cmds.makeIdentity(apply=True, t=1, r=1, s=1)

        # twist_node = cmds.deformer(type="twist")
        # cmds.setAttr(twist_node.startAngle, self.startangle)
        # cmds.delete(self.combined_name, ch=True)
        # cmds.makeIdentity(apply=True, t=1, r=1, s=1)
        pass

    def deform_to_curve(self):
        """Apply cylinders to selected curvewarp"""
        # Select combined mesh and rotate 90 degrees on z axis, clean, then
        # curve, apply curvewarp deformer, then accesss curve warp alignment
        # attribute and set it to Z, last make keep length attribute false

        # cmds.select(self.combined_name)
        # cmds.rotate(0, 0, 90, self.combined_name)
        # cmds.makeIdentity(apply=True, t=1, r=1, s=1)
        # cmds.delete(self.combined_name, ch=True)
        # curve_warp = cmds.deformer(type="curveWarp")
        # cmds.setAttr(curve_warp.alignment, X)
        # cmds.setAttr(curve_warp.keep_length, false)
        pass

    # Utility Functions: Functions that assist other functions to keep code
    # short.
    def get_name(self):
        """Retrieve name of the currently selected object's poly node"""
        # This should not be used for multiple selections, only returns name of
        # the first one
        selected = cmds.ls(selection=True)

        if selected:
            obj_name = selected[0]
        node_name = "poly" + obj_name[1:]
        return node_name


class UICreation():

    def __init__(self):
        pass


def main():
    # Runs the classes and makes an instance
    pass


if __name__ == "__main__":
    main()
