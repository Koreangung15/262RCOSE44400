#!/usr/bin/env python3
"""Linux VM의 메모리 사용률을 약 65%까지 높이고 유지합니다."""

import time


def memory_usage():
    with open("/proc/meminfo", encoding="utf-8") as info:
        values = {line.split(":")[0]: int(line.split()[1]) * 1024 for line in info}
    total = values["MemTotal"]
    available = values["MemAvailable"]
    return total, available, 100 * (1 - available / total)


def main():
    target = 65
    blocks = []
    print(f"목표 사용률: {target}% | 종료: Ctrl+C", flush=True)
    try:
        while True:
            total, available, usage = memory_usage()
            if usage < target:
                size = min(16 * 1024 * 1024, int(total * target / 100 - (total - available)))
                block = bytearray(max(4096, size))
                # 실제 RAM을 사용하도록 각 메모리 페이지에 값을 씁니다.
                for offset in range(0, len(block), 4096):
                    block[offset] = 1
                blocks.append(block)
                time.sleep(0.1)
            else:
                print(f"현재 메모리 사용률: {usage:.1f}%", flush=True)
                time.sleep(5)
    except KeyboardInterrupt:
        print("\n종료: 할당한 메모리를 해제합니다.")
    finally:
        blocks.clear()


if __name__ == "__main__":
    main()
