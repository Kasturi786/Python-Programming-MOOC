import pytest

from spawners import Spawn, CoinSpawn


class DummyWindow:
    def __init__(self, w):
        self._w = w

    def get_width(self):
        return self._w


class DummyImage:
    def __init__(self, w):
        self._w = w

    def get_width(self):
        return self._w


def test_spawn_update():
    s = Spawn(spawn_interval=100, min_spawn_interval=50)
    assert s.spawn_counter == 0
    s.update()
    assert s.spawn_counter == 1


def test_coinspawn_no_generate_before_interval():
    cs = CoinSpawn()
    cs.spawn_counter = cs.spawn_interval - 1
    res = cs.generate(DummyWindow(800), DummyImage(32), robot=type("R", (), {"x": 0})())
    assert res is None


def test_coinspawn_generate_and_interval_reduction():
    cs = CoinSpawn()
    called = []

    def fake_create(x, y, image, window, **kwargs):
        called.append((x, y))
        return "spawned"

    cs._create_object = fake_create
    cs.spawn_counter = cs.spawn_interval
    res = cs.generate(DummyWindow(800), DummyImage(32), robot=type("R", (), {"x": 10})())
    assert res == "spawned"
    assert cs.spawn_counter == 0
    assert cs.spawn_interval >= cs.min_spawn_interval
