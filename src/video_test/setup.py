from setuptools import find_packages, setup
import glob

package_name = 'video_test'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[

        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob.glob('launch/*.launch.py')),

    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='shin',
    maintainer_email='shin@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'img_pub_node = video_test.img_pub_node:main',
            'detecting_node = video_test.detecting_node:main',
            'barcode_reader_node = video_test.barcode_reader_node:main',
            'mat_test = video_test.flask_test:main',
            'button_node = video_test.button_node:main',
        ],
    },
)
