import maya.cmds as cmds


# Add cylinder count, twist degree, and curve parameters
class MeshCreation():

    def __init__(self):
        # Instance variables from parameters:
        # cylinder count, twist degree (start angle attribute), curve

        # Class instance variables
        # cylinder list = [], name list = [], combined_name = ""
        pass

    # Mesh manipulation functions: functions directly creating or interacting
    # with the mesh
    def create_cylinders():
        """Create and subdivide cylinders then assign to cylinder and name
        list """
        # function variables:
        # current index = 0
        # subdivision value = 40

        # for i in range(cylinder count):
        #    create cylinder
        #   current_name = get_name()
        #    name_list.append(current_name)
        #   cylinder_list.append(name_list[current index])
        #   match current index:
        #       case 0:
        #           cmds.setattr(current_name.subdivisionsHeight, subValue)
        #           cmds.delete(current_name, ch=True)
        #           cmds.makeIdentity(apply=True, t=1, r=1, s=1)
        #       case 1:
        #           cmds.setattr(current_name.subdivisionsHeight, subValue)
        #           cmds.move(left, current_name)
        #           cmds.delete(current_name, ch=True)
        #           cmds.makeIdentity(apply=True, t=1, r=1, s=1)
        #       case 2:
        #           cmds.setattr(current_name.subdivisionsHeight, subValue)
        #           cmds.move(up, current_name)
        #           cmds.delete(current_name, ch=True)
        #           cmds.makeIdentity(apply=True, t=1, r=1, s=1)
        #       case 3:
        #           cmds.setattr(current_name.subdivisionsHeight, subValue)
        #           cmds.move(right, current_name)
        #           cmds.delete(current_name, ch=True)
        #           cmds.makeIdentity(apply=True, t=1, r=1, s=1)
        #       case 4:
        #           cmds.setattr(current_name.subdivisionsHeight, subValue)
        #           cmds.move(down, current_name)
        #           cmds.delete(current_name, ch=True)
        #           cmds.makeIdentity(apply=True, t=1, r=1, s=1)
        #       current index += 1

        pass

    def twist_cylinders():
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

    def deform_to_curve():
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
    def get_name():
        """Retrieve name of the currently selected object"""
        # This should not be used for multiple selections, only returns name of
        # the first one
        # selected = cmds.ls(selection=True)

        # if selected:
        # obj_name = selected[0]
        # return obj_name
        pass


class UICreation():

    def __init__(self):
        pass


def main():
    # Runs the classes and makes an instance
    pass


if __name__ == "__main__":
    main()
