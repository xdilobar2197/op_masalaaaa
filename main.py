# op_masalaaaa




class Futbolchi:
    def __init__(self, ism, jamoa, gol_soni, yosh):
        self.ism = ism
        self.jamoa = jamoa
        self.gol_soni = gol_soni
        self.yosh = yosh

    def score_goal(self, count):
        self.gol_soni += count

    def get_info(self):
        return f"Ism: {self.ism}, Jamoa: {self.jamoa}, Gollar: {self.gol_soni}, Yosh: {self.yosh}"

