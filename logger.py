import logging

logger=logging.getLogger('my_ml')
logger.setLevel('ERROR')

console_handler=logging.StreamHandler()
console_handler.setLevel('ERROR')

file_handler=logging.FileHandler('errors.log')
file_handler.setLevel('ERROR')

formatter=logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
console_handler.setFormatter(formatter)
file_handler.setFormatter(formatter)

logger.addHandler(console_handler)
logger.addHandler(file_handler)