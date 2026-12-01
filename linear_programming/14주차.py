import numpy as np
import matplotlib.pyplot as plt


# 공통 그리기 도우미: 축·격자·범례 설정
def decorate(title=None, legend=True):
    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.axis("equal")
    plt.grid(alpha=0.3)
    if legend:
        plt.legend()
    if title:
        plt.title(title)


# ───────────── 실습 1: 선형변환으로 제조원가 계산 ─────────────
def lab1():
    # 행: 재료비, 인건비, 기타 경비 / 열: 제품 A, B
    P = np.array([
        [4000, 3500],
        [3000, 3500],
        [1500, 2000]
    ])

    def T(x):
        return P @ np.array(x)

    a = float(input("제품 A 생산 규모(만원, Enter=3): ") or 3)
    b = float(input("제품 B 생산 규모(만원, Enter=2): ") or 2)

    x = np.array([a, b])
    y = np.array([1, 1])  # 추가 주문: A·B 각각 1만 원어치
    cost = T(x)

    for name, value in zip(["재료비", "인건비", "기타 경비"], cost):
        print(f"{name}: {value:,.0f}원")
    print(f"총제조원가: {cost.sum():,.0f}원")

    # 표준행렬의 각 열 확인
    print("\nT(e1):", T([1, 0]))
    print("T(e2):", T([0, 1]))

    # 생산 규모 4배 → 비용도 4배
    print("\nT(4x):", T(4 * x))
    print("배수 관계 일치:", np.allclose(T(4 * x), 4 * T(x)))

    # 두 주문 합산 → 각각의 비용을 더한 것과 같음
    print("\nT(x+y):", T(x + y))
    print("덧셈 관계 일치:", np.allclose(T(x + y), T(x) + T(y)))


# ───────────── 실습 2: x축에 대한 반사 ─────────────
def lab2():
    # 각 열이 꼭짓점: (-1,4), (3,1), (2,6)
    V = np.array([[-1, 3, 2], [4, 1, 6]])
    A = np.array([[1, 0], [0, -1]])  # x축 반사행렬
    W = A @ V

    print("반사된 꼭짓점:\n", W.T)

    plt.figure(figsize=(6, 7))
    plt.fill(V[0], V[1], color="tab:blue", alpha=0.3, label="Original")
    plt.fill(W[0], W[1], color="tab:orange", alpha=0.3, label="Reflected")
    plt.scatter(V[0], V[1], color="tab:blue")
    plt.scatter(W[0], W[1], color="tab:orange")
    decorate("Reflection across the x-axis")
    plt.show()


# ───────────── 실습 3: 직선 y = -x에 대한 반사 ─────────────
def lab3():
    # 삼각형의 꼭짓점을 열로 배치
    V = np.array([[-1, 3, 2], [4, 1, 6]])
    A = np.array([[0, -1], [-1, 0]])
    W = A @ V

    print("반사된 꼭짓점:\n", W.T)

    plt.figure(figsize=(7, 7))
    plt.fill(V[0], V[1], color="tab:blue", alpha=0.3, label="Original")
    plt.fill(W[0], W[1], color="tab:orange", alpha=0.3, label="Reflected")
    plt.scatter(V[0], V[1], color="tab:blue")
    plt.scatter(W[0], W[1], color="tab:orange")
    plt.plot([-7, 7], [7, -7], "r--", label="y = -x")
    decorate("Reflection across y = -x")
    plt.show()


# ───────────── 실습 4: 50° 회전 (점과 곡선 y = x²) ─────────────
def lab4():
    phi = np.deg2rad(50)
    c, s = np.cos(phi), np.sin(phi)
    A = np.array([[c, -s], [s, c]])

    # 주어진 다섯 점을 회전
    x = np.array([-2, -1, 0, 0.5, 3])
    V = np.array([x, x**2])
    W = A @ V
    print("회전된 다섯 점:\n", np.round(W.T, 4))

    # 부드러운 곡선으로 그리기
    t = np.linspace(-2, 3, 300)
    curve = np.array([t, t**2])
    rotated = A @ curve

    plt.figure(figsize=(7, 7))
    plt.plot(curve[0], curve[1], color="tab:blue", label="Original")
    plt.plot(rotated[0], rotated[1], color="tab:orange",
             label="Rotated 50 degrees")
    plt.scatter(V[0], V[1], color="tab:blue")
    plt.scatter(W[0], W[1], color="tab:orange")
    decorate()
    plt.show()


# ───────────── 실습 5: 90° 회전과 덧셈 관계 (평행사변형) ─────────────
def lab5():
    A = np.array([[0, -1], [1, 0]])  # 90도 반시계 회전
    u = np.array([4, 1])
    v = np.array([2, 3])

    print("T(u) =", A @ u)
    print("T(v) =", A @ v)
    print("T(u+v) =", A @ (u + v))
    print("덧셈 관계 일치:",
          np.allclose(A @ (u + v), A @ u + A @ v))

    # 평행사변형: 원점 → u → u+v → v
    P = np.column_stack(([0, 0], u, u + v, v))
    Q = A @ P

    plt.figure(figsize=(8, 6))
    plt.fill(P[0], P[1], color="tab:blue", alpha=0.3, label="Original")
    plt.fill(Q[0], Q[1], color="tab:orange", alpha=0.3,
             label="Rotated 90 degrees")
    plt.scatter(P[0], P[1], color="tab:blue")
    plt.scatter(Q[0], Q[1], color="tab:orange")
    decorate()
    plt.show()


# ───────────── 실습 6: 수평 층밀림 (정사각형) ─────────────
def lab6():
    # 한 변의 길이가 2인 정사각형
    P = np.array([[0, 2, 2, 0], [0, 0, 2, 2]])
    A = np.array([[1, 3], [0, 1]])  # 층밀림 행렬
    Q = A @ P

    print("변환된 꼭짓점:\n", Q.T)

    plt.figure(figsize=(10, 4))
    plt.fill(P[0], P[1], color="tab:blue", alpha=0.3,
             label="Original square")
    plt.fill(Q[0], Q[1], color="tab:orange", alpha=0.3, label="Sheared")
    plt.scatter(P[0], P[1], color="tab:blue")
    plt.scatter(Q[0], Q[1], color="tab:orange")
    decorate("Horizontal shear: x'=x+3y, y'=y")
    plt.show()


# ───────────── 실습 7: 층밀림 + 가로 축소 합성 (글자 N) ─────────────
def lab7():
    # 각 열이 문자 N의 꼭짓점
    D = np.array([
        [0, 0.5, 0.5, 6, 6, 5.5, 5.5, 0],
        [0, 0, 6.42, 0, 8, 8, 1.58, 8]
    ])

    A = np.array([[1, 0.25], [0, 1]])  # 층밀림
    S = np.array([[0.75, 0], [0, 1]])  # 가로만 0.75배

    AD = A @ D
    SAD = S @ AD  # 층밀림 → 가로 축소

    print("합성행렬:\n", S @ A)
    print("변환된 좌표:\n", np.round(SAD, 4))

    fig, axes = plt.subplots(1, 3, figsize=(12, 5))
    titles = ["Original N", "Sheared N", "Sheared + x scaled to 75%"]

    for ax, points, title in zip(axes, [D, AD, SAD], titles):
        ax.fill(points[0], points[1],
                color="lightpink", edgecolor="tab:blue")
        ax.axhline(0, color="black", linewidth=0.8)
        ax.axvline(0, color="black", linewidth=0.8)
        ax.set_xlim(-1, 9)
        ax.set_ylim(-1, 9)
        ax.set_aspect("equal")
        ax.grid(alpha=0.3)
        ax.set_title(title)

    plt.tight_layout()
    plt.show()


# ───────────── 실행: 필요 없는 실습은 주석 처리하세요 ─────────────
if __name__ == "__main__":
    for i, lab in enumerate([lab1, lab2, lab3, lab4, lab5, lab6, lab7], 1):
        print(f"\n===== 실습 {i} =====")
        lab()