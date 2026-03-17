import time   ## 시간 지연을 위한 라이브러리 
from pymcprotocol import Type3E  ## 미쯔비시 mc 프로토콜 3e  통신 라이브러리 
from pymodbus.client import ModbusTcpClient ## ls plc 통신을  위해쓰는 모드버스 TCP 클아이언트 라이브러리 

# 1. PLC 설정
## 미쯔비시 설정 ip와 포트 
mitsu_plc = Type3E()
## LS PLC 설정 ip와 포트 
ls_plc = ModbusTcpClient("192.168.1.10", port=502)

print("--- 양쪽 PLC 카운터 쓰기 테스트 시작 ---")

try:
    mitsu_plc.connect("192.168.1.30", 2000)
    print("✅ 미쓰비시 PLC 연결 성공")

    if ls_plc.connect():
        print("✅ LS PLC 연결 성공")
        
        counter = 0  # 1초마다 증가할 공용 카운터 변수

        while True:
            # 100이 되면 0으로 리셋 (공용)
            if counter >= 100:
                counter = 0

            # --- [미쓰비시 쓰기 작업] ---
            # D20 ~ D40 (총 21개) 값 생성
            m_write_values = [(counter + i) % 100 for i in range(21)]
            mitsu_plc.batchwrite_wordunits(headdevice="D20", values=m_write_values)

            # --- [LS 쓰기 작업] ---
            # %MW40 ~ %MW49 (총 10개) 값 생성
            l_write_values = [(counter + i) % 100 for i in range(10)]
            ls_plc.write_registers(40, l_write_values)

            # --- [읽기 작업] ---
            m_data = mitsu_plc.batchread_wordunits(headdevice="D0", readsize=10)
            l_response1 = ls_plc.read_holding_registers(0, count=10)
            l_response2 = ls_plc.read_holding_registers(30, count=10)

            # --- [데이터 출력] ---
            m_vals = m_data if m_data else ["Error"] * 10
            l_vals1 = l_response1.registers if not l_response1.isError() else ["Error"] * 10
            
            # 상단에 카운터 상태 출력
            print(f"\n🔄 [COUNTER: {counter}] ----------------------------------")
            print(f"📡 미쓰비시 쓰기: D20~D40 ({len(m_write_values)}개 완료)")
            print(f"📡 LS 쓰기: %MW40~%MW49 ({len(l_write_values)}개 완료)")
            
            # 읽어온 데이터 일부 출력 (확인용)
            print(f"[READ] Mitsu(D0): {m_vals[0]} | LS(%MW0): {l_vals1[0]}")
            print("-" * 60)

            # 카운터 증가 및 1초 대기
            counter += 1
            time.sleep(1)
            
    else:
        print("❌ LS PLC 연결 실패")

except Exception as e:
    print(f"🚨 에러 발생: {e}")

finally:
    mitsu_plc.close()
    ls_plc.close()
    print("🔌 PLC 연결 종료")