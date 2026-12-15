import argparse
import os
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parent

DUMP_OPTIONS = [
    "--single-transaction",
    "--routines",
    "--events",
    "--triggers",
    "--no-tablespaces",
    "--set-gtid-purged=OFF",
    "--column-statistics=0"
]

QUERIES = [
    "SELECT * FROM Gyms ORDER BY gym_id",
    "SELECT * FROM GymBranches ORDER BY branch_id",
    "SELECT * FROM Users ORDER BY user_id",
    "SELECT * FROM Members ORDER BY member_id",
    "SELECT * FROM TrainingClasses ORDER BY class_id",
    "SELECT * FROM TrainingSessions ORDER BY session_id",
    "SELECT * FROM Bookings ORDER BY member_id, session_id",
    "SELECT * FROM v_MemberOverview ORDER BY member_id",
    "SELECT * FROM v_SessionAvailability ORDER BY session_id",
    "SELECT * FROM v_BookingDetails ORDER BY member_id, session_id",
    "SELECT * FROM v_BranchStatistics ORDER BY branch_id",
    "SELECT * FROM v_BranchStatistics_Report ORDER BY branch_id",
]

class Lab:
    def __init__(self,args):
        self.args = args

    def run(self, service, program, options, data=None):
        env = os.environ.copy()

        if self.args.native_bin:
            port = self.args.source_port if service == "mysql" else self.args.restore_port
            password_var = "SOURCE_ROOT_PASSWORD" if service == "mysql" else "RESTORE_ROOT_PASSWORD"
            env["MYSQL_PWD"] = os.environ[password_var]
            cmd = [
                str(Path(self.args.native_bin) / program),
                "--no-defaults",
                "--protocol=TCP",
                "-h127.0.0.1",
                f"-P{port}",
                "-uroot",
                *options
            ]
        else:
            cmd = [
                "docker", "compose", "exec", "-T",
                service, "sh", "-c",
                'export MYSQL_PWD="$MYSQL_ROOT_PASSWORD"; exec "$@"',
                "sh", program, "-uroot", *options
            ]

        result = subprocess.run(
            cmd,
            input=data,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=ROOT,
            env=env
        )

        if result.returncode:
            raise RuntimeError(
                f"{program} failed on {service}: "+
                result.stderr.decode(errors="replace")
            )
        return result.stdout
#this method allows execution of sql queries against either mysql container
    def sql(self, service, statement, database=None):
        options = [
            "--default-character-set=utf8mb4",
            "--batch",
            "--raw",
            "--skip-column-names"
        ]
        if database:
            options.append(database)
        return self.run(
            service, "mysql", options,
             statement.encode("utf-8"))

    #backup method
    def backup(self, path):
        if path.exists():
            raise FileExistsError(
                "Backup already exists: "
            )
        path.parent.mkdir(parents=True, exist_ok=True)

        data = self.run(
            "mysql", "mysqldump",
            [*DUMP_OPTIONS, "GymDB"]
        )
        if not data or b"CREATE TABLE" not in data:
            raise RuntimeError(
                "Dump does not contain the expected schema."
            )
        with path.open("xb") as stream:
            stream.write(data)
        print(f"Backup saved to : {path.name}")

    #rsestore method
    def restore(self, path):
        if not path.is_file():
            raise FileNotFoundError("Backup file not found")
        count = self.sql(
            "restore",
            "SELECT COUNT(*) FROM information_schema.tables "
            "WHERE table_schema = 'GymDB';"
        )

        if int(count.strip()) !=0:
            raise RuntimeError(
                "Restore database is not empty"
            )
        self.sql(
            "restore",
            (ROOT / "12_restore_agare_FORE.sql").read_text(encoding="utf-8")
        )
        self.run(
            "restore", "mysql",
            ["--default-character-set=utf8mb4","GymDB"],
            path.read_bytes()
        )
        self.sql(
            "restore",
            (ROOT / "13_restore_grants_EFTER.sql").read_text(encoding="utf-8")
        )
        print("Database restored successfully")

    #verify backup method
    def verify(self):
        for query in QUERIES:
            source = self.sql("mysql",query,"GymDB")
            target = self.sql("restore",query,"GymDB")

            if source != target:
                raise AssertionError(
                    "Source and restore differ for: "+ query
                )
        for service in ["mysql", "restore"]:
            orphan = self.sql(service,"""
                SELECT COUNT(*) FROM Bookings AS b
                LEFT JOIN Members AS m
                   ON m.member_id = b.member_id
                LEFT JOIN TrainingSessions AS ts
                    ON ts.session_id = b.session_id
                WHERE m.member_id IS NULL
                   OR ts.session_id IS NULL
            ""","GymDB")
            if int(orphan.strip()) != 0:
                raise AssertionError(
                    "Booking without a valid parent."
                )
        print("Database verified successfully, all seven tables and five views match.")
        print("No orphan bookings found")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "action",
        choices=["backup", "restore", "verify","all"]
    )
    parser.add_argument(
        "--file",
        type=Path,
        default=ROOT / "backup" / "GymDB.sql"
    )
    parser.add_argument("--native-bin",default=None)
    parser.add_argument(
        "--source-port",
        type=int,
        default=3317
    )
    parser.add_argument("--restore-port",type=int,default=3318)

    args = parser.parse_args()
    lab = Lab(args)

    try:
        if args.action in ["backup", "all"]:
            lab.backup(args.file)

        if args.action in ["restore", "all"]:
            lab.restore(args.file)
        if args.action in ["verify", "all"]:
            lab.verify()

    except (OSError, RuntimeError, AssertionError) as e:
        print(f"Failed with {e}")
        raise SystemExit(1)

if __name__ == "__main__":
    main()

