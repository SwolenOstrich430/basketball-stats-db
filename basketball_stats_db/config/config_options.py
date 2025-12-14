MAXIMUM_POOL_SIZE = 20 

class ConfigOptions():
    def __init__(self, pool_size: int):
        self.pool_size = pool_size

    def _set_pool_size(self, pool_size: int):
        assert pool_size is not None 
        assert pool_size < MAXIMUM_POOL_SIZE
        self.pool_size = pool_size

    def _get_pool_size(self) -> int:
        return self.pool_size