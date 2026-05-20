"""PD Controller — proportional + derivative feedback.

과제 명세는 problem.html 참조.
"""
from __future__ import annotations


class PDController:
    def __init__(self, kp: float, kd: float, dt: float):
        self.kp = kp
        self.kd = kd
        self.dt = dt
        self.prev_error: float | None = None

    def step(self, reference: float, measure: float) -> float:
        # TODO: PD 제어 식을 구현하시오.
        # 인터페이스: reference (목표), measure (현재) 를 받아 제어 입력 u 를 반환
        # - error = reference - measure  (부호 주의)
        # - 첫 호출 (prev_error 가 None) 시: D 항 기여를 0 으로 (분모 0 / spike 회피)
        # - 두 번째 호출부터: d_error = (error - prev_error) / dt
        # - u = kp * error + kd * d_error
        # - 호출 끝에 prev_error 갱신 잊지 말 것
        # - 일반 형태: `u = Kp · 오차 + Kd · 오차의 시간 미분` (`오차 = 목표 − 현재`)
        # - 미분 근사: `(오차 − 이전오차) / dt`
        # - **첫 호출**: 이전 오차가 없으므로 D 기여를 0 으로 두고 P 항만 반환. 그 다음 `prev_error` 를 현재 오차로 설정.
        # - **호출 끝**: `self.prev_error` 를 잊지 말고 갱신해야 다음 호출에서 D 가 정상 동작.
        error = reference - measure
        if self.prev_error is None:
            u = self.kp * error
            self.prev_error = error
            return u
        d_error = (error - self.prev_error) / self.dt
        u = self.kp * error + self.kd * d_error
        self.prev_error = error
        return u
