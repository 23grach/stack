# Notes

The cache holds checkout rows for 30 minutes. After a price change the old total still shows. Users pay the stale amount. Flush the cache on price writes. A full rewrite is not required.
