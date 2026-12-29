def calculate_acceleration(vx, target, accel):
    if vx < target:
        return min(accel, target - vx)
    elif vx > target:
        return -min(accel, vx - target)
    return 0
