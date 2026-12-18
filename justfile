default:
    @just --list

# every skill script's tests; browser tests need a live Chrome and run by hand
test:
    scripts/run-tests
