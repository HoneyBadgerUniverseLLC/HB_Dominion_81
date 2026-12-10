# SPDX-License-Identifier: GPL-3.0-only
"""Offline protocol simulation. Never connects to real machines."""
from protocol.wire import Frame, PING, STATUS, PONG, STATUS_REPLY, ERROR

NODES = {1: ("MAC STUDIO", 1), 2: ("VEGA II", 1),
         3: ("COLOSSUS/3090", 0), 4: ("PHOENIX/OS", 0)}


def reply(raw: bytes) -> bytes:
    request = Frame.decode(raw)
    op, payload = request.operation, request.payload
    if op == PING and not payload:
        return Frame(request.sequence, PONG).encode()
    if op == STATUS and len(payload) == 1:
        node = payload[0]
        if node in NODES:
            return Frame(request.sequence, STATUS_REPLY,
                         bytes((node, NODES[node][1]))).encode()
        code = 3
    elif op in (PING, STATUS):
        code = 2
    else:
        code = 1
    return Frame(request.sequence, ERROR, bytes((code,))).encode()


def main():
    print("HB DOMINION/81 - OFFLINE SIMULATION")
    assert Frame.decode(reply(Frame(0, PING).encode())).operation == PONG
    for seq, (node, (name, _)) in enumerate(NODES.items(), 1):
        response = Frame.decode(reply(Frame(seq, STATUS, bytes((node,))).encode()))
        print(f"{name:16} {'READY' if response.payload[1] else 'UNAVAILABLE'}")
    print("No real systems contacted.")


if __name__ == "__main__":
    main()
