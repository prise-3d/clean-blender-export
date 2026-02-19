bl_info = {
    "name": "Clean Blend Export",
    "author": "Samuel Delepoulle",
    "version": (1, 6),
    "blender": (3, 0, 0),
    "location": "File > Export > Clean Export (.blend)",
    "description": "Applies transforms, handles multi-user, and clears parenting. (WTFPL License)",
    "category": "Import-Export",
}

import bpy
import os
from datetime import datetime

class EXPORT_OT_clean_blend(bpy.types.Operator):
    """Clean and Export (Includes Linked Data)"""
    bl_idname = "export.clean_blend"
    bl_label = "Clean Export (.blend)"
    bl_options = {'REGISTER', 'UNDO'}

    export_mode: bpy.props.EnumProperty(
        name="Export Mode",
        items=[
            ('VISIBLE', "Visible", "Export all objects currently visible"),
            ('SELECTED', "Selected", "Export only selected objects"),
            ('ALL', "All", "Export every object in the file"),
        ],
        default='VISIBLE',
    )

    def execute(self, context):
        original_path = bpy.data.filepath
        if not original_path:
            self.report({'ERROR'}, "Save your working file first!")
            return {'CANCELLED'}

        # 1. Identify objects to keep (Names only, before making local)
        if self.export_mode == 'SELECTED':
            objects_to_keep = [obj.name for obj in context.selected_objects]
        elif self.export_mode == 'VISIBLE':
            objects_to_keep = [obj.name for obj in context.view_layer.objects if not obj.hide_viewport]
        else: # ALL
            objects_to_keep = [obj.name for obj in bpy.data.objects]

        if not objects_to_keep:
            self.report({'ERROR'}, "No objects found!")
            return {'CANCELLED'}

        # Save current state
        bpy.ops.wm.save_mainfile()
        
        folder = os.path.dirname(original_path)
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
        export_name = f"Clean_Export_{timestamp}.blend"
        export_path = os.path.join(folder, export_name)

        # --- DESTRUCTIVE PROCESS STARTS HERE ---

        # 2. Make Linked Data Local
        # We make everything local to ensure modifiers and transforms can be applied
        bpy.ops.object.make_local(type='ALL')

        # 3. Selection cleanup
        bpy.ops.object.select_all(action='DESELECT')
        for name in objects_to_keep:
            obj = bpy.data.objects.get(name)
            if obj:
                obj.select_set(True)

        # 4. Delete everything else
        bpy.ops.object.select_all(action='INVERT')
        bpy.ops.object.delete()

        # 5. Handle remaining objects
        bpy.ops.object.select_all(action='SELECT')
        remaining_objs = context.selected_objects
        
        # Clear Parenting but keep transformation
        bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
        
        # Make single user (crucial for multi-users and newly localized data)
        bpy.ops.object.make_single_user(type='SELECTED_OBJECTS', object=True, obdata=True)

        for obj in remaining_objs:
            context.view_layer.objects.active = obj
            
            # Convert to Mesh (Bakes Modifiers/Geo Nodes)
            bpy.ops.object.convert(target='MESH')
            
            # Apply All Transforms (Forces Scale 1.0)
            bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)

        # 6. Final Purge (removes unused data blocks)
        for i in range(3):
            bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)

        # 7. Save and Reload original
        bpy.ops.wm.save_as_mainfile(filepath=export_path, check_existing=False)
        bpy.ops.wm.open_mainfile(filepath=original_path)
        
        self.report({'INFO'}, f"Export Successful (All Data Local): {export_name}")
        return {'FINISHED'}

    def invoke(self, context, event):
        return context.window_manager.invoke_props_dialog(self)

def menu_func_export(self, context):
    self.layout.operator(EXPORT_OT_clean_blend.bl_idname, text="Clean Export (.blend)...")

def register():
    bpy.utils.register_class(EXPORT_OT_clean_blend)
    bpy.types.TOPBAR_MT_file_export.append(menu_func_export)

def unregister():
    bpy.utils.unregister_class(EXPORT_OT_clean_blend)
    bpy.types.TOPBAR_MT_file_export.remove(menu_func_export)

if __name__ == "__main__":
    register()