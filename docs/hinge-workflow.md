# From a hinge line to an interactive medicine box

[Watch the four-step replay on the project page](https://odgsrobot.github.io/object-decoupled-3dgs-sparse-demo/#hinge-workflow) · [Open the MP4](assets/media/odgs/hinge-construction.mp4) · [See the robot open the medicine box](assets/media/odgs/medicine-box-third-person.gif)

[![Three landmarks on the medicine box, two on the hinge and a third on the intended cut](assets/media/odgs/hinge-construction.jpg)](https://odgsrobot.github.io/object-decoupled-3dgs-sparse-demo/#hinge-workflow)

### 1. Mark the hinge

For the medicine box and microwave, a large vision-language model suggested the hinge line in an image of the object. A person can mark the line instead. Only this initial cue differs; after it is supplied, the same program handles the remaining asset preparation automatically. The geometric input to the program is expressed in the object's reconstruction frame: two points on the hinge define its axis, their midpoint is the pivot, and a third, off-axis point specifies which plane through the line separates the parts. An image line by itself does not specify a three-dimensional cutting plane.

### 2. Separate the housing and the moving link

The instance identity learned during reconstruction selects the entire object. The program then partitions its Gaussian primitives by the signed distance of their centers from the cutting plane. Both parts retain their Gaussian shape and appearance attributes. A narrow overlap at the cut avoids a gap in the resting model.

### 3. Give each link a collision surface

For each part the pipeline builds a triangle mesh from its filtered point cloud. The Gaussian model supplies appearance; the mesh supplies the surface the gripper can contact. They share a local coordinate frame and are attached to the same rigid link. Mesh visibility is a display setting, independent of collision detection.

### 4. Turn the joint

An Isaac Sim revolute joint connects the lid to the fixed housing. The configured limits for the medicine box and microwave are 0 to 90 degrees. The moving link carries both the Gaussian centers and their orientations, as well as the collision surface; the housing stays still in the object's frame. Changing the angle does not retrain the Gaussians.

The silent replay visualizes sampled centers and mesh edges from the actual medicine-box asset. The angle label denotes rotation from the asset's reference pose, not an externally measured lid angle. Green edges indicate that the collision proxy is being displayed. The separate rollout link above shows rendered robot interaction.
