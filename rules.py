RULES = {
    "XSS": ["<script", "alert(", "onerror=", "onload="],
    "SQLi": ["' OR '1'='1", "UNION SELECT", "DROP TABLE", "--"],
    "CMDi": ["; ls", "; whoami", "&&", "|"]
}
