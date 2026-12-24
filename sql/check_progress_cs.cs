using System;
using System.Data.SQLite;

try {
    var conn = new SQLiteConnection("Data Source=D:/d/sql/omop_cdm_54.db;Version=3;");
    conn.Open();
    
    var cmdTotal = conn.CreateCommand();
    cmdTotal.CommandText = "SELECT COUNT(*) FROM concept";
    var total = Convert.ToInt64(cmdTotal.ExecuteScalar());
    
    var cmdTranslated = conn.CreateCommand();
    cmdTranslated.CommandText = "SELECT COUNT(*) FROM concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''";
    var translated = Convert.ToInt64(cmdTranslated.ExecuteScalar());
    
    var cmdPending = conn.CreateCommand();
    cmdPending.CommandText = "SELECT COUNT(*) FROM concept WHERE concept_name_cn IS NULL OR concept_name_cn = ''";
    var pending = Convert.ToInt64(cmdPending.ExecuteScalar());
    
    conn.Close();
    
    Console.WriteLine("=".PadRight(60));
    Console.WriteLine($"[{DateTime.Now:yyyy-MM-dd HH:mm:ss} GMT+8] Database Translation Progress Check");
    Console.WriteLine("=".PadRight(60));
    Console.WriteLine($"Total:        {total:N}");
    Console.WriteLine($"Translated:   {translated:N}");
    Console.WriteLine($"Pending:      {pending:N}");
    Console.WriteLine();
    if (total > 0) {
        Console.WriteLine($"Progress:     {(translated * 100.0 / total):F2}%");
    }
    Console.WriteLine("=".PadRight(60));
    
} catch (Exception ex) {
    Console.WriteLine($"SQLite Error: {ex.Message}");
}