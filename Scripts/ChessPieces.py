class WhitePawn:
    def __init__(self, position_index:list):
        self.row = position_index[0]
        self.column = position_index[1]
        

    def forward(self, steps):
        self.row += steps