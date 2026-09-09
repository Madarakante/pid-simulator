class DCMotor:
    def __init__(self, J=0.01, B=0.1, K=1.0):
        self.J = J
        self.B = B
        self.K = K
        self.theta = 0.0
        self.omega = 0.0

    def update(self, voltage, dt):
        alpha = (self.K * voltage - self.B * self.omega) / self.J
        self.omega += alpha * dt
        self.theta += self.omega * dt
        return self.theta

    def reset(self):
        self.theta = 0.0
        self.omega = 0.0
