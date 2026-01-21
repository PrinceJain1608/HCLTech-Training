import logging
# default file mode ="append"
logging.basicConfig(level=logging.INFO,filename="basicFile.log",filemode='w',format=("%(asctime)s-%(levelname)s:%(message)s"),datefmt='%d-%m-%Y %H:%M:%S')
logging.debug("Debug is running...")
logging.info("info is running...")
logging.warning("warning is running...")   # defaul level is warning
logging.error("error is running...")
logging.critical("critical is running...")