
#!/usr/bin/env bash
echo "List products:"
curl -s http://localhost:8001/products | jq
echo -e "\nCreate order (product_id=1, qty=2):"
curl -s -X POST http://localhost:8002/orders -H "Content-Type: application/json" -d '{"product_id":1,"quantity":2}' | jq
echo -e "\nList orders:"
curl -s http://localhost:8002/orders | jq
