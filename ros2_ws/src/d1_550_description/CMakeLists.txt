cmake_minimum_required(VERSION 3.8)
project(d1_550_description)

find_package(ament_cmake REQUIRED)

install(DIRECTORY urdf meshes launch config rviz mjcf
  DESTINATION share/${PROJECT_NAME}
)

ament_package()