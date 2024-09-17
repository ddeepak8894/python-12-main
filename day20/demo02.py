
# def log(level, message):
#     print(f"{level}: {message}")


def logger(level):

    def log_message(message):
        print(f"{level}: {message}")

    return log_message


info_logger = logger("INFO")
debug_logger = logger("DEBUG")

info_logger("This is a info message.")      # INFO: This is a info message.
debug_logger("This is a debug message.")    # DEBUG: This is a debug message.
logger("ERROR")("This is a error message.") # ERROR: This is a error message.