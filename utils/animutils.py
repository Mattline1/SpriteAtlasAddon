
def GetActionFrameCount(action, step=1):
    frame_start = int(action.frame_range[0])
    frame_end = int(action.frame_range[1])
    return ((frame_end - frame_start) // step) + 1