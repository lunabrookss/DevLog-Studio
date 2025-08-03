.PHONY: scan timeline tags

OUT?=out

scan:
	python3 -m devlog.cli scan logs/ --out $(OUT)

timeline:
	python3 -m devlog.cli timeline logs/ --out $(OUT)

tags:
	python3 -m devlog.cli tags logs/ --out $(OUT)

