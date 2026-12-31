# DDTP model admission 479

Background reviews now reserve the admission gate while existing requests drain, with a maximum wait of 1800 seconds. The previous outer lock could starve background reviews. Fifteen local unit tests passed. A live worker was observed holding the admission gate.
