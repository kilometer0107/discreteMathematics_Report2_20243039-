import sys

try:
    import networkx as nx
    import matplotlib.pyplot as plt

except ImportError:
    print("\n[알림] (추가기능) 그래프 시각화를 위해 'networkx'와 'matplotlib' 라이브러리가 필요합니다.")
    print("터미널에서 'pip install networkx matplotlib'을 실행하여 설치해주세요.")
    sys.exit() 

N = 5

def print_matrix(matrix, title):
    print(f"\n--- {title} ---")
    if not matrix:
        print(" (행렬이 비어있습니다) ")
        return
    for row in matrix:
        # 각 원소를 문자열로 변환하여 공백으로 연결함
        print("  "+" ".join(map(str, row)))

def deep_copy_matrix(matrix):
    return [row[:] for row in matrix]

# 1. 관계 행렬 입력 기능
def get_matrix_input(n):
    matrix = []
    print(f"집합 A = {{1, 2, 3, 4, 5}} (n={n})")
    print(f"{n}x{n} 관계 행렬을 입력하세요.")
    print("각 행의 원소는 공백으로 구분하여 0 또는 1을 입력합니다.")
    
    for i in range(n):
        while True:
            try:
                row_str = input(f"행 {i + 1} 입력: ")
                # 공백을 기준으로 나눠 리스트로 변환
                row = [int(x) for x in row_str.split()]
                
                # 입력 개수 확인
                if len(row) != n:
                    print(f" [오류] 정확히 {n}개의 숫자를 입력해야 합니다. 다시 입력하세요.")
                # 0 또는 1인지 확인
                elif not all(x in [0, 1] for x in row):
                    print(f" [오류] 0 또는 1만 입력해야 합니다. 다시 입력하세요.")
                else:
                    matrix.append(row)
                    break # 다음 행
            except ValueError:
                print(" [오류] 숫자로 변환할 수 없습니다. 다시 입력하세요.")
            except Exception as e:
                print(f" [알 수 없는 오류] {e}. 다시 입력하세요.")
                
    return matrix

# 2. 동치 관계 판별 기능

#반사 관계
def is_reflexive(matrix, n):
    for i in range(n):
        if matrix[i][i] == 0:
            return False
    return True

#대칭 관계
def is_symmetric(matrix, n):
    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True

#추이 관계
def is_transitive(matrix, n):
    for i in range(n):
        for j in range(n):
            for k in range(n):
                if matrix[i][j] == 1 and matrix[j][k] == 1:
                    if matrix[i][k] == 0:
                        return False
    return True

# 3. 동치 관계일 경우 동치류 출력 기능

def print_equivalence_classes(matrix, n):
    print("\n--- 동치류 출력 ---")
    visited = [False] * n
    
    for i in range(n):
        if not visited[i]:
            current_class = set() 
            for j in range(n):
                if matrix[i][j] == 1:
                    current_class.add(j + 1)
                    visited[j] = True
            
            print(f"원소 {i + 1}의 동치류 [ {i + 1} ] = {current_class}")

# 4. 폐포 구현 기능

#반사 폐포 생성
def get_reflexive_closure(matrix, n):
    closure = deep_copy_matrix(matrix)
    for i in range(n):
        closure[i][i] = 1
    return closure

#대칭 폐포 생성
def get_symmetric_closure(matrix, n):
    closure = deep_copy_matrix(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            if closure[i][j] == 1 or closure[j][i] == 1:
                closure[i][j] = 1
                closure[j][i] = 1
    return closure

#추이 폐포 생성
def get_transitive_closure(matrix, n):
    closure = deep_copy_matrix(matrix)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                closure[i][j] = closure[i][j] or (closure[i][k] and closure[k][j])
    return closure


# 5. 유향 그래프 시각화 기능 (-------------------------------->>>>>>>>>>>>>> 추가기능)
def visualize_graph(matrix, n, title="Graph Visualization"):
    try:
        G = nx.DiGraph() # 유향 그래프 생성
        
        G.add_nodes_from(range(1, n + 1))
        
        edges = []
        for i in range(n):
            for j in range(n):
                if matrix[i][j] == 1:
                    edges.append((i + 1, j + 1)) # (i+1) -> (j+1)
        G.add_edges_from(edges)

        plt.figure(figsize=(8, 6))
        
        try:
            pos = nx.kamada_kawai_layout(G)
        except Exception:
            pos = nx.spring_layout(G, seed=42)

        nx.draw(G, pos, 
                with_labels=True,
                node_color="#a0cbe2",
                node_size=700,
                font_size=10,
                font_weight="bold",
                edge_color="gray",
                arrows=True,
                arrowstyle='->',
                arrowsize=15)
        
        plt.title(title)
        plt.show()

    except Exception as e:
        print(f"\n[시각화 오류] 그래프를 그리는 중 문제가 발생했습니다: {e}")


# 메인 함수
def main():
    try:
        # 1. 관계 행렬 입력
        R = get_matrix_input(N)
        print_matrix(R, "입력된 관계 행렬 (R)")
        
        # 2. 동치 관계 판별
        is_ref = is_reflexive(R, N)
        is_sym = is_symmetric(R, N)
        is_trans = is_transitive(R, N)

        print("\n=== 1. 초기 관계 R 판별 ===")
        print(f"  - 반사 관계 (Reflexive):   {'O' if is_ref else 'X'}")
        print(f"  - 대칭 관계 (Symmetric):   {'O' if is_sym else 'X'}")
        print(f"  - 추이 관계 (Transitive):  {'O' if is_trans else 'X'}")

        is_equiv = is_ref and is_sym and is_trans

        # 3-1. 동치 관계일 경우
        if is_equiv:
            print("\n[결론] 입력된 관계 R은 동치 관계입니다.")
            print_equivalence_classes(R, N)
            visualize_graph(R, N, "관계 R의 유향 그래프")
            
        # 3-2. 동치 관계가 아닐 경우 (폐포 생성)
        else:
            print("\n[결론] 입력된 관계 R은 동치 관계가 아닙니다.")
            print("\n=== 2. 동치 폐포 생성 시작 ===")
            
            R_closure = deep_copy_matrix(R) 

            # 반사 폐포 생성 (맞다면)
            if not is_ref:
                print("\n  --- (1) 반사 폐포 r(R) 생성 ---")
                print_matrix(R_closure, "변환 전")
                R_closure = get_reflexive_closure(R_closure, N)
                print_matrix(R_closure, "r(R) 생성 후")
            else:
                print("\n  --- (1) 반사 관계를 만족하므로 통과 ---")

            # 대칭 폐포 생성 (맞다면)
            if not is_sym:
                print("\n  --- (2) 대칭 폐포 s(r(R)) 생성 ---")
                print_matrix(R_closure, "변환 전")
                R_closure = get_symmetric_closure(R_closure, N)
                print_matrix(R_closure, "s(r(R)) 생성 후")
            else:
                print("\n  --- (2) 대칭 관계를 만족하므로 통과 ---")

            
            # 추이 폐포 생성 (맞다면)
            is_trans_now = is_transitive(R_closure, N)
            
            if not is_trans_now:
                print("\n  --- (3) 추이 폐포 t(s(r(R))) 생성 ---")
                print_matrix(R_closure, "변환 전")
                R_closure = get_transitive_closure(R_closure, N)
                print_matrix(R_closure, "t(s(r(R))) 생성 후 (최종 동치 폐포)")
            else:
                # s(r(R)) 행렬이 이미 추이성을 만족하는 경우
                print("\n  --- (3) (s(r(R))이) 추이 관계를 만족하므로 통과 ---")
            
            # 4-1. 폐포 변환 후 재판별
            print("\n=== 3. 최종 동치 폐포 행렬 판별 ===")
            
            final_ref = is_reflexive(R_closure, N)
            final_sym = is_symmetric(R_closure, N)
            final_trans = is_transitive(R_closure, N)

            print(f"  - 반사 관계: {'O' if final_ref else 'X'}")
            print(f"  - 대칭 관계: {'O' if final_sym else 'X'}")
            print(f"  - 추이 관계: {'O' if final_trans else 'X'}")

            if final_ref and final_sym and final_trans:
                print("\n[결론] 생성된 동치 폐포는 동치 관계입니다.")

                # 4-2. 동치류 출력
                print_equivalence_classes(R_closure, N)

                #5. 시각화 진행 (추가기능)
                visualize_graph(R_closure, N, "최종 동치 폐포의 유향 그래프")
                
            else:
                print("\n[오류] 폐포 생성 후에도 동치 관계가 아닙니다.")

    except KeyboardInterrupt:
        print("\n\n프로그램 실행을 중단합니다.")
        sys.exit(0)

# 실행부
if __name__ == "__main__":
    main()