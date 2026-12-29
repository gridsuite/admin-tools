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
from functions.plateform.plateform import check_server_status
from functions.plateform.plateform import get_plateform_info

#
# Sharing links of the modification-references nested in a composite used to be registered in directory-server as
# STUDY_NODE_NETWORK_MODIFICATION. directory-server deletes them at startup (Liquibase) and they are now registered as
# STUDY_NODE (rootContainerId: studyId, containerId: nodeId).
# To be run right after the deployment: network-modification-server, the source of truth, finds the groups holding
# modification-references (at their root or nested in composites at any depth) and asks the recreation of their sharing links
# (RECREATE notifications -> study-server -> directory-server).
#
# @author Maissa Souissi <maissa.souissi at rte-france.com>
#

parser = argparse.ArgumentParser(description='Send requests to the gridsuite services to recreate the sharing links of the modification-references (at the root of the nodes or nested in composites)', )

parser.add_argument("-n", "--dry-run", help="test mode will only check that the servers are up, without recreating anything",
                    action="store_true")

args = parser.parse_args()
dry_run = args.dry_run

print("---------------------------------------------------------")
print("Composite network modifications sharing links recreation script")
if dry_run:
    print("dry-run=" + str(dry_run) + " -> will run without recreating anything (test mode)")
if constant.DEV:
    print("DEV=" + str(constant.DEV) + " -> hostnames configured for a local execution (172.17.0.1:xxxx)")
print("\n")

# The recreation goes through network-modification-server, study-server and directory-server
for server_hostname in [constant.MODIFICATION_SERVER_HOSTNAME, constant.STUDY_SERVER_HOSTNAME, constant.DIRECTORY_SERVER_HOSTNAME]:
    if not check_server_status(server_hostname): sys.exit()
    print("\n")
plateformName = get_plateform_info()['redirect_uri']

print("---------------------------------------------------------")
print("This script will apply on plateform = " + plateformName)
print("\n")
print("===> network-modification-server, study-server and directory-server seem OK ! The script can proceed")
print("\n")

if dry_run:
    print("Nothing has been impacted (dry-run)")
else:
    print("Composite network modifications sharing links recreation processing...")
    group_uuids = recreate_modification_references_sharing_links()
    print("Recreation asked for the sharing links of " + str(len(group_uuids)) + " groups")
    print("The links are recreated asynchronously (network-modification-server -> study-server -> directory-server): "
          "check the study-server logs for errors")
    print("End of recreation")
recreate_composite_network_modifications_sharing_links.py
recreate_composite_network-modifications_sharing_links.py