PYTHON_IMAGE := python:3.12
WEB_ROOT := public

export CHECK_TIMEOUT_SECONDS CHECK_MEMORY CHECK_SCRATCH_SIZE CHECK_TMP_SIZE

.PHONY: check

check:
	@./tests/container/check-stock "$(PYTHON_IMAGE)" "$(WEB_ROOT)"
