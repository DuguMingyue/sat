Scale Axis computation 3D
===

This software computes 3D scale axis representations for a 3D mesh.
See details of this method in the paper

Balint Miklos, Joachim Giesen, Mark Pauly:
Discrete Scale Axis Representations for 3D Geometry.
ACM Transactions on Graphics, SIGGRAPH 2010

and the thesis

Balint Miklos: The Scale Axis Transform
PhD Thesis, ETH Zurich, 2010

Example usage
===

scale-axis.bat dolphin

Computes the scale axis of the dolphin.off file from the current
directory with delta = 0.01 and s = 1.1 and is equivalent to

scale-axis.bat dolphin 0.01 1.1

All results will be in the dolphin-0.01 directory including the 
mesh of the scale axis mesh: scale-1.1-dolphin-0.01.

For other delta or s values simply specify them in this order

scale-axis.bat <mesh-without-extension> <delta> <s>

Playing with the parameters
===

The computation time mainly depends on delta. The lower delta is, the
higher the computation time and the precition of the conversion to union
of balls. I discourage using delta smaller than 0.003, and the value 0.01
is a reasonable choice for average objects. For shapes with tiny features
or thin sheets compared to the bounding box consider decreasing delta for
better results.

The second parameter, s is the simplification factor. 1.1 usually keeps all
major features and removes the noisy branches of the medial axis. For
higher s values more simplification of the shape happens.


More details
===

Input:

Watertight triangle surface mesh. OFF format. Consider using
the free software MeshLab for conversion and cleaning up your mesh.

Output:

A directory with computed structures, which includes a set of
balls approximating the shape (*.woff), a volume mesh (*.mesh) that
was used for generation of the balls and can be visualized using medit
http://www.ann.jussieu.fr/~frey/software.html. Additionaly a proprietary
intermediary file (*.moff) is saved that is used to compute the scale
axis, and the final scale axis mesh which
is named scale-*.off. An additional descriptor file (*.medrep) keeps 
track of which structures have been already computed.

The binary

The Mesecina binary used for computation can be run in graphical user
interface mode. But it is a development tool, so the user interface and
parameters might not be straightforward for an external user.


Copyright Balint Miklos, Applied Geometry Group, ETH Zurich 2006-2011

Contact: balint.miklos@gmail.com
http://www.balintmiklos.com
http://code.google.com/p/mesecina