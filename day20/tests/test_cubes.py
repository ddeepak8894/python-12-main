from myapp.geometry3d import Cube


class TestCube:

    # method called once for creating objects needed for tests
    # like fixture in function based testing
    def setup_method(self):
        self.my_cube = Cube(5)

    # method called once at the end for deinitializing objects
    def teardown_method(self):
        self.my_cube = None

    def test_calc_volume(self):
        expected = 5 * 5 * 5
        actual = self.my_cube.calc_volume()
        assert actual == expected

    def test_calc_surfacearea(self):
        expected = 6 * 5 * 5
        actual = self.my_cube.calc_surfacearea()
        assert actual == expected
