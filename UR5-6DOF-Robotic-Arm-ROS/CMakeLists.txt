cmake_minimum_required(VERSION 3.0.2)

project(ur5_6dof_description)

find_package(catkin REQUIRED)

catkin_package()

include_directories(
  ${catkin_INCLUDE_DIRS}
)

install(
  DIRECTORY launch rviz urdf meshes
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}
)

install(
  FILES package.xml
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}
)
