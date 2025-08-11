# =============================================================================
# MEAN-REVERSION SKELETON STRATEGY
# =============================================================================
class MeanReversionStrategy:
    def __init__(self, tick_threshold=0.02):
        self.th = tick_threshold

    def target_position(self, row):
        spread = row['ask'] - row['bid']
        if spread > self.th:
            return -1
        if spread < self.th * 0.5:
            return 1
        return 0
