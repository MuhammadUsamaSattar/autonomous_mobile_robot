from setuptools import find_packages, setup
from glob import glob

package_name = 'world'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*')),
        ('share/' + package_name + '/worlds', glob('worlds/*')),
        ('share/' + package_name + '/config', glob('config/*')),
        ('share/' + package_name + '/map', glob('map/*')),
        ('share/' + package_name + '/models/HusarionLogo/meshes/', glob('models/HusarionLogo/meshes/*')),
        ('share/' + package_name + '/models/X2/meshes/', glob('models/X2/meshes/*')),
        ('share/' + package_name + '/models/X2/materials/textures/', glob('models/X2/materials/textures/*')),
        ('share/' + package_name + '/models/X2/', ['models/X2/model.config']),
        ('share/' + package_name + '/models/X2/', ['models/X2/model.sdf']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='usama',
    maintainer_email='usama@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
        ],
    },
)
