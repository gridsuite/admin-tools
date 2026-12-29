 #
# Copyright (c) 2026, RTE (http://www.rte-france.com)
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.
#

import argparse
import constant
import sys

from functions.modifications.modifications import recreate_modification_references_sharing_links
from functions.plateform.plateform import check_server_status, get_plateform_info

#
# To be run right after the deployment of the version in which directory-server deletes the
# STUDY_NODE_NETWORK_MODIFICATION sharing links: they are recreated as STUDY_NODE ones.
# network-modification-server finds all the groups holding modification-references (directly or nested in composites)
# and asks the recreation of their links (RECREATE notifications -> study-server -> directory-server).
#
# @author Maissa Souissi <maissa.souissi at rte-france.com>
#

parser = argparse.ArgumentParser(description='Send a request to network-modification-server to recreate the sharing links of the modification-references')
parser.add_argument("-n", "--dry-run", action="store_true",
                    help="test mode: only check that the servers are up, without recreating anything")

args = parser.parse_args()
dry_run = args.dry_run

print("---------------------------------------------------------")
print("Modification references sharing links recreation script")
if dry_run:
    print("dry-run=" + str(dry_run) + " -> will run without recreating anything (test mode)")
if constant.DEV:
    print("DEV=" + str(constant.DEV) + " -> hostnames configured for a local execution (172.17.0.1:xxxx)")
print("\n")

# The recreation goes through network-modification-server, study-server and directory-server
for server_hostname in [constant.MODIFICATION_SERVER_HOSTNAME, constant.STUDY_SERVER_HOSTNAME, constant.DIRECTORY_SERVER_HOSTNAME]:
    if not check_server_status(server_hostname):
        sys.exit()
    print("\n")
plateform_name = get_plateform_info()['redirect_uri']

print("---------------------------------------------------------")
print("This script will apply on plateform = " + plateform_name)
print("\n")
print("===> network-modification-server, study-server and directory-server seem OK ! The script can proceed")
print("\n")

if dry_run:
    print("Nothing has been impacted (dry-run)")
else:
    print("Modification references sharing links recreation processing...")
    group_uuids = recreate_modification_references_sharing_links()
    print("Recreation asked for the sharing links of " + str(len(group_uuids)) + " groups")
    print("The links are recreated asynchronously (network-modification-server -> study-server -> directory-server): "
          "check the study-server logs for errors")
    print("End of recreation")
